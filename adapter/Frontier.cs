namespace IC2.Experiments;

public sealed partial class Strategist
{
    private sealed record Policy(bool localPayments, bool siegeProjection,
        bool protectRecruiters, bool protectFerries, bool immediateJoin,
        bool counterattack, double siegeSurvival, double siegeRetention, double counterWin,
        bool heavyInfantrySchedule, bool observeRecruitment);

    private readonly Policy _policy = System.Text.Json.JsonSerializer.Deserialize<Policy>(
        Environment.GetEnvironmentVariable("LAB_POLICY") ?? throw new InvalidOperationException("Missing lab policy"))
        ?? throw new InvalidOperationException("Invalid lab policy");

    private string StandingRecruitKind() => _policy.heavyInfantrySchedule
        ? (_recruited % 3 == 2 ? "archers" : "heavy_infantry")
        : NextKind();

    private void ObserveRoster(Stack army)
    {
        if (!_policy.observeRecruitment || army.Units < 8) return;
        var units = Roster(army).Units;
        var heavySlots = units.Count(unit => unit.UnitTypeId == "heavy_infantry");
        var archerSlots = units.Count(unit => unit.UnitTypeId == "archers");
        var heavyTroops = units.Where(unit => unit.UnitTypeId == "heavy_infantry").Sum(unit => unit.Troops);
        var archerTroops = units.Where(unit => unit.UnitTypeId == "archers").Sum(unit => unit.Troops);
        Console.Error.WriteLine($"roster,{_turn},{army.Id},{units.Count},{heavySlots},{archerSlots},{army.Troops},{heavyTroops},{archerTroops}");
    }

    // The Strategist issues direct transfers only. The fleet purse is a different source.
    private bool TownInReach(string id)
    {
        var force = _seat.Reads.Force(_seat.Token,id);
        return force != null && _map.Near(_map.At(force.X,force.Y))
            .Any(t => _townAt.TryGetValue(t,out var c) && (c.Owner == Me || !Hostile(c.Owner)));
    }

    private bool ProjectedDanger(Stack army, CityFact town, int tile)
    {
        if (!_policy.siegeProjection || town.Id == _gather) return false;
        // Approximate the original 1..15% attrition from the two visible strengths.
        var ratio = Math.Clamp(6.0 * town.Defence / Math.Max(1, army.Siege), 1, 15);
        var now = Roster(army);
        var projected = now with { Units = now.Units.Select(u => u with
            { Troops = (int)(u.Troops * (1 - ratio / 100)) }).Where(u => u.Troops > 0).ToArray() };
        return _armies.Values.Any(e => e.Nation != Me && (e.Nation == town.Owner || Hostile(e.Nation))
            && _map.Distance(tile,e.Tile) <= settings.AvoidTiles
            && Risk(FocusForecast.Estimate(projected,Roster(e),false,UseFocusV3)));
    }

    private bool Risk(FocusForecast odds) => odds.Win < _policy.siegeSurvival || odds.OwnRetained < _policy.siegeRetention;

    private bool Interrupt(Stack army, string role)
    {
        bool enabled = role == "hire" ? _policy.protectRecruiters : _policy.protectFerries;
        if (!enabled || !Threatened(army.Tile,army)) return false;
        var reach = Reach(army);
        void Finish(string reason)
        {
            _reserved.Add(army.Id);
            _recruiters.Remove(army.Id);
            _boarding.Remove(army.Id);
            _following.Remove(army.Id);
            Tally(army,reason);
            Console.Error.WriteLine($"decision,{_turn},{army.Id},{role},{reason}");
        }
        foreach (var mate in Mine.Where(b => _policy.immediateJoin && b.Id != army.Id && !_reserved.Contains(b.Id)
            && !_recruiters.Contains(b.Id) && b.Moves == 0 && b.Units + army.Units <= 20
            && b.Troops + army.Troops <= settings.StackMen && !Threatened(b.Tile,b))
            .OrderByDescending(b => b.Troops).ThenBy(b => b.Id,StringComparer.Ordinal))
        {
            var step = reach.Where(x => _map.Distance(x.Key,mate.Tile)==1)
                .OrderBy(x => x.Value).ThenBy(x => x.Key).Select(x=>x.Key).FirstOrDefault(-1);
            if (step < 0) continue;
            Go(army,step);
            if (Order("join-armies",("army_id",mate.Id),("absorbed_army_id",army.Id)))
            {
                Finish("join");
                ReadArmies();
                return true;
            }
            Finish("join-refused");
            ReadArmies();
            return true;
        }

        if (army.Moves <= 0) return false;
        var safe = reach.Where(x => !Threatened(x.Key,army)).OrderBy(x=>x.Value)
            .ThenBy(x=>x.Key).Select(x=>x.Key).FirstOrDefault(-1);
        if (safe >= 0)
        {
            Go(army,safe);
            Finish("escape");
            return true;
        }

        var hostiles = _armies.Values.Where(e => Hostile(e.Nation)).ToArray();
        var enemies = hostiles.Where(e => _map.Distance(army.Tile, e.Tile) <= settings.AvoidTiles).ToArray();
        int Gap(int tile) => enemies.Min(e => _map.Distance(tile,e.Tile));
        var exit = reach.Keys.OrderByDescending(Gap).ThenBy(t=>reach[t]).ThenBy(t=>t).First();
        // The exit can bring the army within reach of a different hostile force.
        double hold = hostiles.Where(e => _map.Distance(exit, e.Tile) <= settings.AvoidTiles)
            .Min(e => Forecast(army,e,false).OwnRetained);
        foreach (var e in enemies.OrderByDescending(e => Forecast(army,e,true).OwnRetained))
        {
            var odds = Forecast(army,e,true);
            if (!_policy.counterattack || odds.OwnRetained <= hold || odds.Win < _policy.counterWin) break;
            var step = reach.Where(x => x.Value < army.Moves && _map.Distance(x.Key,e.Tile)==1)
                .OrderBy(x=>x.Value).ThenBy(x=>x.Key).Select(x=>x.Key).FirstOrDefault(-1);
            if (step < 0) continue;
            Go(army,step);
            bool ok = Order("attack-army",("army_id",army.Id),("target_army_id",e.Id));
            Finish(ok ? "counter" : "attack-refused");
            ReadArmies();
            ReadCities();
            ReadNations();
            return true;
        }
        if (exit == army.Tile) return false;
        Go(army,exit);
        Finish("gain-distance");
        return true;
    }

    private void ObserveDefence()
    {
        ReadNations();
        foreach (var a in Mine)
        {
            ObserveRoster(a);
            var threats = _armies.Values.Where(b => b.Nation != Me && _map.Distance(a.Tile,b.Tile)<=32)
                .Select(b => $"{b.Id}:{b.Tile}:{_map.Distance(a.Tile,b.Tile)}:{_nations[b.Nation].RelationToYou}:{Forecast(a,b,false).Win:R}");
            Console.Error.WriteLine($"end,{_turn},{a.Id},{a.Tile},{Threatened(a.Tile,a)},{_did.GetValueOrDefault(a.Id,"reserved").Replace(',','/')},{string.Join('|',threats)}");
        }
    }
}
