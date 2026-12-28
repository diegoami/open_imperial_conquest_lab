namespace IC2.Experiments;

public sealed partial class Strategist
{
    private sealed record Policy(bool localPayments, bool siegeProjection,
        bool protectRecruiters, bool protectFerries, bool immediateJoin,
        bool counterattack, double siegeSurvival, double siegeRetention, double counterWin,
        bool heavyInfantrySchedule, bool observeRecruitment, bool recoverFieldArmies, bool observeRecovery,
        string archerReplacement, bool budgetAwareRecruitment, bool earlyPayments, bool observeMercenaryPay,
        bool fieldStrengthOverride, bool observeFieldOverride);

    private readonly Policy _policy = System.Text.Json.JsonSerializer.Deserialize<Policy>(
        Environment.GetEnvironmentVariable("LAB_POLICY") ?? throw new InvalidOperationException("Missing lab policy"))
        ?? throw new InvalidOperationException("Invalid lab policy");

    private string StandingRecruitKind() => _policy.heavyInfantrySchedule
        ? (_recruited % 3 == 2 ? "archers" : "heavy_infantry")
        : NextKind();

    private int _archerSlots;

    private readonly record struct StandingOrder(string Kind, int Troops)
    {
        public int Price => Troops / 200 * Kinds[Kind].Price;
        public int QuarterlyPay => Troops / 200 * Kinds[Kind].Pay;
        public int BudgetCost(int ahead) => Price + (ahead * Troops / 200 * Kinds[Kind].Pay);
    }

    private bool SubmitStandingOrder(string city, StandingOrder order) => Order("recruit-standing",
        ("city_id", city), ("unit_type_id", order.Kind), ("troops", order.Troops));

    private void StandingEvent(string action)
    {
        if (_policy.observeRecruitment) Console.Error.WriteLine($"decision,{_turn},standing,standing,{action}");
    }

    private bool TryStandingOrder(string city, ref StandingOrder order, int budget, int ahead)
    {
        if (budget < order.BudgetCost(ahead)) return false;
        if (order.Kind != "archers") return SubmitStandingOrder(city, order);
        if (TryFieldOverride(city, ref order, budget, ahead)) return true;

        var type = _policy.archerReplacement;
        bool replace = type is not (null or "off") && _archerSlots % 4 == 3;
        if (replace)
        {
            StandingEvent("replacement-offered");
            var alternative = type == "heavy" ? new StandingOrder("heavy_infantry", Kinds["heavy_infantry"].Size)
                : new StandingOrder("light_infantry", int.Parse(type!.AsSpan("light-".Length), System.Globalization.CultureInfo.InvariantCulture));
            if (budget < alternative.BudgetCost(ahead))
                StandingEvent("replacement-unaffordable");
            else if (SubmitStandingOrder(city, alternative))
            {
                order = alternative;
                _archerSlots++;
                StandingEvent("archer-slot");
                StandingEvent("replaced-" + type);
                return true;
            }
            else
                StandingEvent("replacement-refused");
        }

        if (!SubmitStandingOrder(city, order)) return false;
        _archerSlots++;
        StandingEvent("archer-slot");
        if (replace) StandingEvent("archer-fallback");
        return true;
    }

    private int _fieldReviewedTurn = -1;

    private bool TryFieldOverride(string city, ref StandingOrder order, int budget, int ahead)
    {
        if ((!_policy.fieldStrengthOverride && !_policy.observeFieldOverride) || !FocusPlanning
            || _fieldReviewedTurn == _turn) return false;
        _fieldReviewedTurn = _turn;
        FieldOverrideEvent("considered");

        var heavy = new StandingOrder("heavy_infantry", Kinds["heavy_infantry"].Size);
        if (heavy.BudgetCost(ahead) > budget)
        {
            FieldOverrideEvent("heavy-unaffordable");
            return false;
        }

        var enemies = _armies.Values.Where(enemy => Hostile(enemy.Nation)).ToArray();
        if (enemies.Length == 0)
        {
            FieldOverrideEvent("no-visible-hostiles");
            return false;
        }

        int[] fromTown = _map.MarchTo(Tile(_cities[city]));
        var siegeReady = Mine.Where(army => army.Troops > 0 && army.Units < 20 && army.Troops + heavy.Troops <= settings.StackMen
            && fromTown[army.Tile] <= 60 && _goals.TryGetValue(army.Id, out var goal)
            && _cities.TryGetValue(goal, out var target) && Hostile(target.Owner)
            && army.Siege >= target.Defence * settings.SiegeMargin)
            .OrderBy(army => fromTown[army.Tile]).ThenBy(army => army.Id, StringComparer.Ordinal).ToList();
        if (siegeReady.Count == 0)
        {
            FieldOverrideEvent("no-siege-ready-army");
            return false;
        }

        bool endangered = false;
        foreach (var army in siegeReady)
        {
            string goal = _goals[army.Id];
            int targetTile = Tile(_cities[goal]);
            var threats = enemies.Where(enemy => _map.Distance(army.Tile, enemy.Tile) <= settings.AvoidTiles
                || _map.Distance(targetTile, enemy.Tile) <= settings.AvoidTiles).ToArray();
            if (!threats.Any(enemy => Dangerous(army, enemy))) continue;
            endangered = true;
            var roster = Roster(army);
            var bows = WithRecruit(roster, order);
            var foot = WithRecruit(roster, heavy);
            var archerOdds = threats.Select(enemy => FocusForecast.Estimate(bows, Roster(enemy), false, UseFocusV3)).ToArray();
            var heavyOdds = threats.Select(enemy => FocusForecast.Estimate(foot, Roster(enemy), false, UseFocusV3)).ToArray();
            double gain = heavyOdds.Min(odds => odds.Win) - archerOdds.Min(odds => odds.Win);
            if (gain < 0.10 || heavyOdds.Min(odds => odds.OwnRetained) < archerOdds.Min(odds => odds.OwnRetained)) continue;

            FieldOverrideEvent("eligible");
            if (_policy.observeFieldOverride)
                Console.Error.WriteLine($"field-recruit,{_turn},{army.Id},{goal},{(int)Math.Round(gain * 10_000)}");
            if (!_policy.fieldStrengthOverride) return false;
            if (!SubmitStandingOrder(city, heavy))
            {
                FieldOverrideEvent("refused");
                return false;
            }
            order = heavy;
            _archerSlots++;
            StandingEvent("archer-slot");
            FieldOverrideEvent("accepted");
            return true;
        }

        FieldOverrideEvent(endangered ? "forecast-gain-too-small" : "no-dangerous-nearby-army");
        return false;
    }

    // Both hypothetical battalions use the human seat's earliest mobilization quality.
    private static IC2.Host.Observation.ForceView WithRecruit(IC2.Host.Observation.ForceView roster, StandingOrder order) =>
        roster with { Units = [.. roster.Units, new(order.Kind, order.Troops, 4, null, false)] };

    private void FieldOverrideEvent(string action)
    {
        if (_policy.observeFieldOverride) Console.Error.WriteLine($"decision,{_turn},standing,field-recruit,{action}");
    }

    private readonly Queue<string> _recentBudgetOrders = new();
    private int? _lastRecruitmentCapTurn;

    private bool TryBudgetStandingOrder(string city, int standingBudget, int ahead, int bills, int population,
        out StandingOrder order)
    {
        var heavy = new StandingOrder("heavy_infantry", Kinds["heavy_infantry"].Size);
        int projectedNet = Net - bills;
        int budget = Math.Min(standingBudget, _money - _floor + 2 * Math.Min(0, projectedNet));
        double support = Math.Min(Math.Clamp(budget / (3.0 * heavy.Price), 0, 1),
            Math.Clamp(projectedNet / (3.0 * heavy.QuarterlyPay), 0, 1));
        double heavyGoal = 0.15 + ((2.0 / 3) - 0.15) * support;
        double archerGoal = 0.55 + ((1.0 / 3) - 0.55) * support;
        int heavyOrders = _recentBudgetOrders.Count(kind => kind == "heavy_infantry");
        int archerOrders = _recentBudgetOrders.Count(kind => kind == "archers");
        double nextCount = _recentBudgetOrders.Count + 1;
        double mobilizationScale = _lastRecruitmentCapTurn is { } cap && _turn - cap <= 6 ? 4 : 20;

        double Value(StandingOrder option)
        {
            double need = option.Kind switch
            {
                "heavy_infantry" => heavyGoal - heavyOrders / nextCount,
                "archers" => archerGoal - archerOrders / nextCount,
                _ => 1 - heavyGoal - archerGoal - (_recentBudgetOrders.Count - heavyOrders - archerOrders) / nextCount,
            };
            double field = option.Troops * Kinds[option.Kind].Weight / 100.0;
            int siege = option.Troops * (option.Kind == "archers" ? 3 : 1);
            int mobilization = 1 + option.Troops / Math.Max(1, 3 * population);
            double pressure = (1 - support) * (option.Price + 4 * option.QuarterlyPay) / 200.0;
            return (field / 6_000 + 0.35 * siege / 12_000) * Math.Max(0.05, 0.25 + need)
                / (1 + pressure + mobilization / mobilizationScale);
        }

        order = Kinds.Select(kind => new StandingOrder(kind.Key, kind.Value.Size))
            .Where(option => option.BudgetCost(ahead) <= budget)
            .OrderByDescending(Value).ThenBy(option => option.Price).ThenBy(option => option.Kind, StringComparer.Ordinal)
            .FirstOrDefault();
        if (order.Troops == 0)
        {
            StandingEvent("budget-no-affordable-order");
            return false;
        }
        if (!SubmitStandingOrder(city, order)) return false;

        _recentBudgetOrders.Enqueue(order.Kind);
        if (_recentBudgetOrders.Count > 12) _recentBudgetOrders.Dequeue();
        string band = support < 0.25 ? "tight" : support >= 0.75 ? "surplus" : "moderate";
        StandingEvent($"budget-{band}-{order.Kind}");
        if (heavy.BudgetCost(ahead) > budget) StandingEvent("budget-trained-while-heavy-unaffordable");
        return true;
    }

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
        return force != null && TownInReach(_map.At(force.X, force.Y));
    }

    private bool TownInReach(int tile) => _map.Near(tile)
            .Any(t => _townAt.TryGetValue(t,out var c) && (c.Owner == Me || !Hostile(c.Owner)));

    private static int MercenaryQuarterlyPay(IEnumerable<IC2.Host.Observation.UnitView> units) => units
        .Where(unit => unit.Mercenary).Sum(unit => unit.Troops / 200 * Kinds[unit.UnitTypeId].Pay * unit.Quality / 5);

    private void PayOnTownVisits()
    {
        if (!_policy.earlyPayments && !_policy.observeMercenaryPay) return;
        foreach (var army in Mine)
        {
            if (army.Money >= 1000 || !TownInReach(army.Tile)) continue;
            int due = MercenaryQuarterlyPay(Roster(army).Units);
            int amount = Math.Min(1000, due + 20) - army.Money;
            if (due <= 0 || amount <= 0) continue;

            if (_policy.observeMercenaryPay) Console.Error.WriteLine($"pay,{_turn},{army.Id},needed,{amount}");
            if (!_policy.earlyPayments) continue;
            bool accepted = Order("transfer-money", ("unit_id", army.Id), ("amount", amount));
            if (_policy.observeMercenaryPay)
                Console.Error.WriteLine($"pay,{_turn},{army.Id},{(accepted ? "accepted" : "refused")},{amount}");
        }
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

    private sealed class RecoveryFollowup(int turn, string army)
    {
        public int Turn { get; } = turn;
        public string Army { get; } = army;
        public bool SeenNextTurn { get; set; }
    }

    private readonly List<RecoveryFollowup> _recoveryFollowups = [];

    private bool RecoverFieldArmy(Stack army)
    {
        if ((!_policy.recoverFieldArmies && !_policy.observeRecovery) || !FocusPlanning || army.Troops == 0
            || _recruiters.Contains(army.Id) || _boarding.Contains(army.Id) || _following.Contains(army.Id)
            || _missions.Any(mission => mission.Stack == army.Id)) return false;

        var hostiles = _armies.Values.Where(other => Hostile(other.Nation)).ToArray();
        var threats = hostiles.Where(other => _map.Distance(army.Tile, other.Tile) <= settings.AvoidTiles
            && Dangerous(army, other)).ToArray();
        if (threats.Length == 0) return false;

        RecoveryEvent(army.Id, "threatened");
        if (threats.All(other => other.Field <= army.Field * settings.AvoidRatio))
            RecoveryEvent(army.Id, "forecast-only");

        var reach = Reach(army);
        var partners = Mine.Where(other => other != army && other.Troops > 0
            && (other.Moves == 0 || _did.ContainsKey(other.Id)) && !_reserved.Contains(other.Id)
            && !_recruiters.Contains(other.Id) && !_boarding.Contains(other.Id) && !_following.Contains(other.Id)
            && _missions.All(mission => mission.Stack != other.Id)
            && other.Units + army.Units <= 20 && other.Troops + army.Troops <= settings.StackMen)
            .OrderByDescending(other => other.Troops).ThenBy(other => other.Id, StringComparer.Ordinal);
        foreach (var partner in partners)
        {
            var step = reach.Where(step => _map.Distance(step.Key, partner.Tile) == 1)
                .OrderBy(step => step.Value).ThenBy(step => step.Key).Select(step => step.Key).FirstOrDefault(-1);
            if (step < 0) continue;
            var roster = Roster(partner);
            var joined = roster with { Units = [.. roster.Units, .. Roster(army).Units] };
            if (hostiles.Any(other => _map.Distance(other.Tile, partner.Tile) <= settings.AvoidTiles
                && Risk(FocusForecast.Estimate(joined, Roster(other), false, UseFocusV3)))) continue;

            RecoveryEvent(army.Id, "merge-option");
            if (!_policy.recoverFieldArmies) return false;
            int start = army.Tile;
            Go(army, step);
            if (army.Tile == step && Order("join-armies", ("army_id", partner.Id), ("absorbed_army_id", army.Id)))
            {
                _goals.Remove(army.Id);
                _reserved.Add(partner.Id);
                ReadArmies();
                RecordRecovery(_armies[partner.Id], "merge");
                return true;
            }
            RecoveryEvent(army.Id, "merge-refused");
            return army.Tile != start;
        }

        if (army.Units >= 20 || Spare < 100) return false;
        var towns = _offers.Where(offer => offer.Troops >= 1500 && army.Troops + offer.Troops <= settings.StackMen
            && (settings.LightMercs || offer.UnitTypeId != "light_infantry")
            && offer.Troops * Kinds[offer.UnitTypeId].Pay / 1000 * offer.Quality + 100 <= Math.Min(Spare, 1000))
            .Select(offer => _map.At(offer.X, offer.Y)).Where(tile => _townAt.TryGetValue(tile, out var town)
                && town.Owner == Me && (army.Supply + town.Supply) * 10_000L >= 15L * army.Troops)
            .ToHashSet();
        if (towns.Count == 0) return false;
        int destination = reach.Where(step => _map.Near(step.Key).Any(towns.Contains) && !Threatened(step.Key, army))
            .OrderBy(step => step.Value).ThenByDescending(step => Pantry(step.Key)).ThenBy(step => step.Key)
            .Select(step => step.Key).FirstOrDefault(-1);
        if (destination < 0) return false;

        RecoveryEvent(army.Id, "refit-option");
        if (!_policy.recoverFieldArmies) return false;
        Go(army, destination);
        if (army.Tile != destination)
        {
            RecoveryEvent(army.Id, "refit-move-refused");
            return false;
        }
        Supply(army);
        int units = army.Units;
        Hire(army);
        RecordRecovery(army, army.Units > units ? "refit" : "moved-without-hire");
        return true;
    }

    private void RecoveryEvent(string army, string action)
    {
        if (_policy.observeRecovery) Console.Error.WriteLine($"decision,{_turn},{army},recovery,{action}");
    }

    private void RecordRecovery(Stack army, string action)
    {
        Tally(army, "recovery-" + action);
        RecoveryEvent(army.Id, action);
        if (_policy.observeRecovery) _recoveryFollowups.Add(new(_turn, army.Id));
    }

    private void ObserveRecovery()
    {
        _recoveryFollowups.RemoveAll(followup =>
        {
            if (_turn <= followup.Turn) return false;
            if (!followup.SeenNextTurn)
            {
                followup.SeenNextTurn = true;
                RecoveryEvent(followup.Army, "next-turn-observed");
                if (_armies.ContainsKey(followup.Army)) RecoveryEvent(followup.Army, "on-land-next-turn");
            }
            if (_turn > followup.Turn + 3) return true;
            if (_did.GetValueOrDefault(followup.Army) is not ("siege" or "batter" or "strike" or "approach" or "army")) return false;
            RecoveryEvent(followup.Army, "mission-within-three-turns");
            return true;
        });
    }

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
        if (_policy.observeRecovery) ObserveRecovery();
        foreach (var a in Mine)
        {
            ObserveRoster(a);
            var threats = _armies.Values.Where(b => b.Nation != Me && _map.Distance(a.Tile,b.Tile)<=32)
                .Select(b => $"{b.Id}:{b.Tile}:{_map.Distance(a.Tile,b.Tile)}:{_nations[b.Nation].RelationToYou}:{Forecast(a,b,false).Win:R}");
            Console.Error.WriteLine($"end,{_turn},{a.Id},{a.Tile},{Threatened(a.Tile,a)},{_did.GetValueOrDefault(a.Id,"reserved").Replace(',','/')},{string.Join('|',threats)}");
        }
    }
}
