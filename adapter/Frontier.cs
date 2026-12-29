using IC2.Host.Observation;

namespace IC2.Experiments;

public sealed partial class Strategist
{
    private sealed record Policy(bool localPayments, bool siegeProjection,
        bool protectRecruiters, bool protectFerries, bool immediateJoin,
        bool counterattack, double siegeSurvival, double siegeRetention, double counterWin,
        bool heavyInfantrySchedule, bool observeRecruitment, bool recoverFieldArmies, bool observeRecovery,
        string archerReplacement, bool budgetAwareRecruitment, bool earlyPayments, bool observeMercenaryPay,
        bool fieldStrengthOverride, bool observeFieldOverride,
        bool councilFleets, bool councilTax, bool councilDefence, bool observeCouncil,
        bool passengerFleet, bool observePassengerFleet);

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

    private const double CouncilCitiesPerRound = 0.127;
    private const double CouncilTalentsPerCity = 1600;
    private const double CouncilMargin = 0.15;
    private const int FleetLead = 12;
    private sealed record CouncilOption(string Kind, double Benefit, double Cost, Route? Route = null,
        string? Army = null, string? Enemy = null, string? Town = null)
    {
        public double NetValue => Benefit - Cost;
    }

    private sealed record CouncilSituation(double Cash, double Training, double Danger, double Urgency, double Sea);
    private CouncilOption? _councilChoice;
    private Route? _preparedRoute;
    private int _preparedUntil;
    private string? _lastCouncilAction;
    private int _lastCouncilTurn = -100;
    private HashSet<string> _councilHomes = [];
    private readonly List<(int Turn, CityFact Town)> _councilGains = [];
    private bool CouncilEnabled => _policy.councilFleets || _policy.councilTax || _policy.councilDefence;

    private void CouncilEvent(string kind, string result, double benefit = 0, double cost = 0)
    {
        if (_policy.observeCouncil)
            Console.Error.WriteLine(FormattableString.Invariant($"council,{_turn},{kind},{result},{benefit:F3},{cost:F3}"));
    }

    private int CouncilTaxRate(int rate)
    {
        _councilChoice = null;
        if (!CouncilEnabled && !_policy.observeCouncil) return rate;

        var homes = Homes.ToArray();
        foreach (var town in homes)
            if (_councilHomes.Count > 0 && !_councilHomes.Contains(town.Id)) _councilGains.Add((_turn, town));
        _councilHomes = homes.Select(town => town.Id).ToHashSet(StringComparer.Ordinal);
        _councilGains.RemoveAll(gain => _turn - gain.Turn >= 12);
        var enemies = _armies.Values.Where(a => Hostile(a.Nation)).ToArray();
        var cash = Math.Clamp(1 - Spare / 4000.0, 0, 1);
        var training = Math.Clamp(_own.Training.Count / 40.0, 0, 1);
        var strain = Math.Clamp((750 - Unity) / 150.0, 0, 1);
        var danger = enemies.Length == 0 ? 0 : (strain + homes.Count(town => town.Loyalty <= 65) / (double)Math.Max(1, homes.Length)) / 2;
        int remaining = Math.Max(0, 480 - _turn);
        int toWin = Math.Max(0, 334 - homes.Length);
        var urgency = remaining < 6 || toWin == 0 || _cities.Count == homes.Length ? 0
            : Math.Clamp(toWin / (remaining * CouncilCitiesPerRound) - 1, 0, 1);
        var situation = new CouncilSituation(cash, training, danger, urgency, 0);
        var fleet = CouncilFleet(situation, homes.Length);
        if (fleet != null) situation = situation with { Sea = Math.Clamp(fleet.Benefit / (FleetLead * CouncilCitiesPerRound), 0, 1) };
        var taxes = CouncilLowerTax(rate, situation, homes, enemies);
        var defence = CouncilDefence(situation, homes, enemies);
        if (_policy.observeCouncil)
            Console.Error.WriteLine(FormattableString.Invariant($"council-state,{_turn},{homes.Length},{_money},{Unity},{situation.Cash:F3},{situation.Training:F3},{situation.Danger:F3},{situation.Urgency:F3},{situation.Sea:F3}"));

        List<CouncilOption> proposals = [];
        Add(fleet, _policy.councilFleets);
        Add(taxes, _policy.councilTax);
        Add(defence, _policy.councilDefence);
        _councilChoice = proposals.OrderByDescending(option => option.NetValue)
            .ThenBy(option => option.Kind, StringComparer.Ordinal).FirstOrDefault();
        if (_councilChoice == null) return rate;
        CouncilEvent(_councilChoice.Kind, "selected", _councilChoice.Benefit, _councilChoice.Cost);
        if (_councilChoice.Kind == "tax" && _own.TaxRatePercent == 10)
            CouncilApplied("tax", "held-low");
        return _councilChoice.Kind == "tax" ? 10 : rate;

        void Add(CouncilOption? proposal, bool enabled)
        {
            if (proposal == null) return;
            var margin = CouncilMargin;
            if (_turn - _lastCouncilTurn <= 3 && _lastCouncilAction is not null)
            {
                if (proposal.Kind != _lastCouncilAction) proposal = proposal with { Cost = proposal.Cost + 0.10 };
                else if (proposal.Kind == "tax") margin = 0.05;
            }
            CouncilEvent(proposal.Kind, proposal.NetValue > margin ? "eligible" : "below-margin", proposal.Benefit, proposal.Cost);
            if (enabled && proposal.NetValue > margin) proposals.Add(proposal);
        }
    }

    private void CouncilApplied(string kind, string result)
    {
        _lastCouncilAction = kind;
        _lastCouncilTurn = _turn;
        CouncilEvent(kind, result);
    }

    private CouncilOption? CouncilFleet(CouncilSituation state, int homeCount)
    {
        if (Unity < settings.HoldUnity || Spare < 4000 || homeCount < 8 || _turn > 460)
            return null;
        var shores = Shores();
        var from = shores.Values.Where(shore => shore.Stacks.Count >= 2 && !LeavesSoon(shores, shore.Id)
            && _routes.All(r => r.From != shore.Id) && _missions.All(mission => mission.Route?.From != shore.Id))
            .OrderBy(shore => shore.RivalTowns - Math.Max(2, Math.Min(settings.Leftover, shore.OwnTowns / 6)))
            .ThenBy(shore => shore.Id).FirstOrDefault();
        if (from == null) return null;
        int localGoal = Math.Max(2, Math.Min(settings.Leftover, from.OwnTowns / 6));
        var localShare = from.Stacks.Count / (double)Math.Max(1, shores.Values.Sum(s => s.Stacks.Count));
        double recentPace = _councilGains.Count(gain => _map.Shores(Tile(gain.Town)).Contains(from.Id)) / 12.0;
        double roundsToLeave = (from.RivalTowns - localGoal) / Math.Max(recentPace, CouncilCitiesPerRound * localShare);
        if (roundsToLeave is <= 0 or > 22) return null;
        var destination = shores.Values.Where(to => to.Id != from.Id && Wanted(shores, to.Id) > 0
            && _routes.All(r => r.To != to.Id) && (to.OwnTowns > 0 || !Hostilities(to.Id)))
            .OrderByDescending(to => to.RivalTowns).ThenBy(to => to.Id).FirstOrDefault();
        if (destination == null || Crossing(from.Id, destination) is not { } crossing) return null;
        if (crossing.Board == crossing.Land)
        {
            CouncilEvent("fleet", "same-turn-strait");
            return null;
        }
        var assigned = _routes.Concat(_missions.Select(m => m.Route).OfType<Route>()).Select(r => r.Fleet).ToHashSet();
        if (_seat.Reads.Fleets(_seat.Token, Me).Any(f => f.Ships >= 20 && !assigned.Contains(f.Id)))
        {
            CouncilEvent("fleet", "idle-fleet-available");
            return null;
        }
        var route = new Route(from.Id, destination.Id, crossing.Board, crossing.Land);
        double benefit = Math.Min(FleetLead, roundsToLeave) * CouncilCitiesPerRound * (1 + 0.25 * state.Urgency);
        double cost = 1300 / CouncilTalentsPerCity * (0.25 + state.Cash);
        return new("fleet", benefit, cost, Route: route);
    }

    private CouncilOption? CouncilLowerTax(int plannedRate, CouncilSituation state, CityFact[] homes, Stack[] enemies)
    {
        if (plannedRate != 40 || Unity > 750 || enemies.Length == 0) return null;
        var exposed = homes.Count(town => town.Loyalty is >= 35 and <= 65 && enemies.Any(enemy =>
            _map.Distance(Tile(town), enemy.Tile) <= settings.AvoidTiles && enemy.Siege >= town.Defence * 0.8));
        if (exposed == 0) return null;
        int taxBase = 4 * _own.TaxBaseQuarterShare;
        int newTax = taxBase / 10;
        int projectedNet = Net - _own.TaxIncome + newTax;
        if (_money + 2 * Math.Min(0, projectedNet) < _floor)
        {
            CouncilEvent("tax", "debt-reserve");
            return null;
        }
        double benefit = exposed * (0.14 + 0.35 * state.Danger);
        double cost = Math.Max(0, taxBase * 0.30) / CouncilTalentsPerCity * (0.25 + state.Cash);
        return new("tax", benefit, cost);
    }

    private CouncilOption? CouncilDefence(CouncilSituation state, CityFact[] homes, Stack[] enemies)
    {
        if (enemies.Length == 0 || (Unity > 750 && _raids.Count == 0)) return null;
        var risk = homes.SelectMany(town => enemies.Where(enemy => enemy.Troops > 0
            && _map.Distance(Tile(town), enemy.Tile) <= 5 && enemy.Siege >= town.Defence)
            .Select(enemy => (Town: town, Enemy: enemy, Proximity: _map.Distance(Tile(town), enemy.Tile))))
            .OrderBy(pair => pair.Proximity).ThenByDescending(pair => pair.Town.Capital)
            .ThenBy(pair => pair.Town.Id, StringComparer.Ordinal).ThenBy(pair => pair.Enemy.Id, StringComparer.Ordinal)
            .Take(6).ToArray();
        CouncilOption? best = null;
        foreach (var (town, enemy, proximity) in risk)
        {
            int cascade = Unity <= 650 ? homes.Count(other => other.Id != town.Id && !other.Capital && other.Loyalty < 65
                && other.Defence < enemy.Siege && _map.Distance(Tile(town), Tile(other)) <= 8) : 0;
            var march = _map.MarchOnceTo(enemy.Tile);
            foreach (var army in Mine.Where(a => a.Moves > 0 && a.Siege >= 3000 && !_boarding.Contains(a.Id)
                && !_recruiters.Contains(a.Id) && _missions.All(mission => mission.Stack != a.Id)
                && march[a.Tile] is > 0 and <= 24))
            {
                if (!CanStrike(army, enemy)) continue;
                double timing = Math.Max(1, (double)march[army.Tile] / 6);
                double benefit = (1 + cascade + (town.Capital ? 2 : 0)) * Forecast(army, enemy, true).Win
                    / (1 + (0.15 * proximity) + (0.50 * timing));
                double cost = timing * CouncilCitiesPerRound * (1 + state.Urgency);
                if (_goals.TryGetValue(army.Id, out var goal) && _cities.TryGetValue(goal, out var objective) && Hostile(objective.Owner))
                    cost += (0.20 * Math.Min(6, Value(objective, army.Siege)));
                var proposal = new CouncilOption("defence", benefit, cost, Army: army.Id, Enemy: enemy.Id, Town: town.Id);
                if (best == null || proposal.NetValue > best.NetValue) best = proposal;
            }
        }
        return best;
    }

    private bool CouncilDefend(Stack army, Dictionary<int, int> reach)
    {
        if (_councilChoice is not { Kind: "defence", Army: var actor, Enemy: { } enemyId, Town: { } townId } || actor != army.Id)
            return false;
        _councilChoice = null;
        if (!_armies.TryGetValue(enemyId, out var enemy) || !Hostile(enemy.Nation) || _cities[townId].Owner != Me
            || _map.Distance(Tile(_cities[townId]), enemy.Tile) > 5 || !CanStrike(army, enemy))
        {
            CouncilEvent("defence", "changed-situation");
            return false;
        }
        var left = _map.MarchOnceTo(enemy.Tile);
        var best = reach.Where(step => left[step.Key] < left[army.Tile] && !Threatened(step.Key, army))
            .OrderBy(step => left[step.Key]).ThenBy(step => step.Value).ThenBy(step => step.Key)
            .Select(step => step.Key).FirstOrDefault(-1);
        if (best < 0)
        {
            CouncilEvent("defence", "no-safe-step");
            return false;
        }
        Go(army, best);
        if (army.Tile != best)
        {
            CouncilEvent("defence", "move-refused");
            return false;
        }
        Supply(army);
        Tally(army, "defend-town");
        CouncilApplied("defence", "redirected");
        return true;
    }

    private bool KeepsPreparation(Route route) => Unity >= settings.HoldUnity
        && ((route == _preparedRoute && _turn <= _preparedUntil) || PreparedPassenger(route) is not null);

    private void CouncilPrepareFleet()
    {
        if (_councilChoice is not { Kind: "fleet", Route: { } route }) return;
        var shores = Shores();
        if (Spare < 4000 || Wanted(shores, route.To) == 0 || Unity < settings.HoldUnity || _routes.Any(other => other.From == route.From))
        {
            CouncilEvent("fleet", "changed-situation");
            return;
        }
        _routes.Add(route);
        Man(route);
        if (route.Fleet == null)
        {
            _routes.Remove(route);
            CouncilEvent("fleet", "no-legal-order");
            return;
        }
        _preparedRoute = route;
        _preparedUntil = _turn + 24;
        CouncilApplied("fleet", "prepared");
    }

    private sealed class CouncilFleetReceipt
    {
        public required int OrderedAt { get; init; }
        public bool Complete, EligiblePassenger, ReadyAtPort, Boarded;
    }

    private readonly Dictionary<string, CouncilFleetReceipt> _councilFleets = new(StringComparer.Ordinal);
    private readonly Dictionary<string, string> _councilWaits = new(StringComparer.Ordinal);
    private readonly HashSet<string> _councilBoardedThisTurn = new(StringComparer.Ordinal);

    private void ObserveCouncilOrder(string verb, System.Text.Json.Nodes.JsonObject args, bool accepted)
    {
        if (verb == "set-tax" && _councilChoice?.Kind == "tax")
        {
            if (accepted) CouncilApplied("tax", "cut");
            else CouncilEvent("tax", "cut-refused");
        }
        if (!accepted) return;
        if (verb == "disembark-army" && args["army_id"] is { } landed && args["x"] is { } x && args["y"] is { } y)
            ObservePassengerLanding(landed.ToString(), _map.Landmass(_map.At(x.GetValue<int>(), y.GetValue<int>())));
        if (!_policy.observeCouncil) return;
        if (verb == "order-fleet" && args["new_fleet_id"] is { } ordered)
        {
            var id = ordered.ToString();
            _councilFleets[id] = new() { OrderedAt = _turn };
            FleetMilestone(id, "ordered");
        }
        if (verb != "embark-army" || args["army_id"] is not { } passenger) return;
        _councilBoardedThisTurn.Add(passenger.ToString());
        if (args["fleet_id"] is { } carried && _councilFleets.TryGetValue(carried.ToString(), out var receipt) && !receipt.Boarded)
        {
            receipt.Boarded = true;
            FleetMilestone(carried.ToString(), "first-boarding");
        }
    }

    private void ObserveCouncilRoute(Route route)
    {
        if (!_policy.observeCouncil || route.Fleet is not { } id || !_fleets.TryGetValue(id, out var fleet)
            || fleet.CarriedArmyId is not null) return;
        var shores = Shores();
        if (!shores.ContainsKey(route.From)) return;
        var passengers = Passengers(route, shores).ToArray();
        if (passengers.Length == 0) return;
        if (_councilFleets.TryGetValue(id, out var receipt) && !receipt.EligiblePassenger)
        {
            receipt.EligiblePassenger = true;
            FleetMilestone(id, "first-eligible-passenger");
        }
        int tile = _map.At(fleet.X, fleet.Y);
        var reason = fleet.UnderConstruction ? "construction"
            : tile != route.Board ? "position"
            : fleet.ConditionPercent < 85 || fleet.SupplyTons < fleet.Ships ? "supply-or-repair" : "other";
        foreach (var passenger in passengers.Where(a => a.Moves > 0 && _map.Distance(a.Tile, route.Board) == 1))
            _councilWaits.TryAdd(passenger.Id, reason);
    }

    private void ObserveCouncilTurnEnd()
    {
        if (!_policy.observeCouncil) return;
        var current = _seat.Reads.Fleets(_seat.Token, Me).ToDictionary(f => f.Id, StringComparer.Ordinal);
        foreach (var (id, receipt) in _councilFleets.ToArray())
        {
            if (!current.TryGetValue(id, out var fleet))
            {
                FleetMilestone(id, receipt.Boarded ? "gone-after-boarding" : "gone-without-boarding");
                _councilFleets.Remove(id);
                continue;
            }
            if (fleet.UnderConstruction) continue;
            if (!receipt.Complete)
            {
                receipt.Complete = true;
                FleetMilestone(id, "completed");
            }
            int tile = _map.At(fleet.X, fleet.Y);
            if (!receipt.ReadyAtPort && fleet.ConditionPercent >= 85 && fleet.SupplyTons >= fleet.Ships
                && (_townAt.GetValueOrDefault(tile)?.Owner == Me || _map.Near(tile).Any(p => _townAt.GetValueOrDefault(p)?.Owner == Me)))
            {
                receipt.ReadyAtPort = true;
                FleetMilestone(id, "ready-at-port");
            }
        }
        foreach (var (passenger, reason) in _councilWaits)
            if (!_councilBoardedThisTurn.Contains(passenger)) FleetMilestone(passenger, "wait-" + reason);
        _councilWaits.Clear();
        _councilBoardedThisTurn.Clear();
        if (_councilChoice is { Kind: "defence" }) CouncilEvent("defence", "native-action-first");
    }

    private void FleetMilestone(string id, string kind) => Console.Error.WriteLine($"fleet-study,{_turn},{id},{kind}");

    // Keep the experiment's deadline tied to the first pre-ferry observation, including unfinished crossings.
    private const int PassengerWindow = 24;
    private const int PassengerLead = 14;
    private const int FleetPace = 20;
    private sealed record PassengerDemand(Route Route, Stack Army, int ArmyTurns, int ReleaseTurns, int CrossingTurns);
    private sealed record PassengerPreparation(Route Route, string Army, int Deadline);
    private PassengerPreparation? _passengerPreparation;
    private PassengerPreparation? _firstPassengerCrossing;
    private bool _firstPassengerLanded;

    private string? PreparedPassenger(Route route) => _passengerPreparation is { } plan
        && route == plan.Route && _turn <= plan.Deadline ? plan.Army : null;

    private void ObservePassengerLanding(string army, int shore)
    {
        if (_firstPassengerCrossing is { } first && army == first.Army && shore == first.Route.To && !_firstPassengerLanded)
        {
            _firstPassengerLanded = true;
            Console.Error.WriteLine($"passenger-crossing,{_turn},{army},landed");
        }
        if (_passengerPreparation is { } plan && army == plan.Army && shore == plan.Route.To)
            _passengerPreparation = null;
    }

    private void PlanPassengerFleet()
    {
        if (!_policy.passengerFleet && (!_policy.observePassengerFleet || _firstPassengerCrossing is not null)) return;
        if (_passengerPreparation is { } previous)
        {
            if (_turn <= previous.Deadline && Unity >= settings.HoldUnity && _routes.Contains(previous.Route)
                && previous.Route.Fleet is { } fleet && _fleets.ContainsKey(fleet)
                && _armies.TryGetValue(previous.Army, out var waiting) && Landmass(waiting) == previous.Route.From)
                return;
            _passengerPreparation = null;
        }
        if (Unity < settings.HoldUnity || _turn > 480 - PassengerWindow) return;
        var shores = Shores();
        var demand = FindPassengerDemand(shores);
        if (demand == null) return;
        var (route, army, armyTurns, releaseTurns, crossingTurns) = demand;
        int treasury = Status().You.Treasury;
        if (_policy.observePassengerFleet && _firstPassengerCrossing == null)
        {
            _firstPassengerCrossing = new(route, army.Id, _turn + PassengerWindow);
            Console.Error.WriteLine($"passenger-crossing,{_turn},{army.Id},opened,{route.From},{route.To},{route.Board},{route.Land},{army.Tile},{army.Troops},{treasury},{Unity},{PassengerWindow}");
        }
        if (!_policy.passengerFleet || route.Fleet is not null
            || _routes.Any(r => r != route && (r.From == route.From || r.Board == route.Board))
            || _missions.Any(mission => mission.Route?.Board == route.Board)) return;

        int spare = Spare + treasury - _money;
        var lane = _map.LaneTo(route.Board);
        int PortDistance(CityFact town) => _map.Near(Tile(town)).Where(_map.IsSea)
            .Select(tile => lane[tile]).DefaultIfEmpty(Geography.Far).Min();
        var ports = Homes.Select(town => (Town: town, Distance: PortDistance(town)))
            .Where(port => port.Distance < Geography.Far).OrderBy(port => port.Distance)
            .ThenBy(port => port.Town.Id, StringComparer.Ordinal).Take(4).ToArray();
        if (ports.Length == 0) return;

        var assigned = _routes.Concat(_missions.Select(mission => mission.Route).OfType<Route>())
            .Select(other => other.Fleet).ToHashSet(StringComparer.Ordinal);
        var idle = _fleets.Values.Where(f => !assigned.Contains(f.Id) && f.CarriedArmyId is null && f.Ships >= 20)
            .Select(f => (Fleet: f, Time: FleetReadyIn(f, lane))).Where(f => f.Time is not null)
            .OrderBy(f => f.Fleet.UnderConstruction).ThenByDescending(f => f.Fleet.Ships)
            .ThenBy(f => f.Fleet.Id, StringComparer.Ordinal).ToArray();
        int load = Math.Min(50_000, army.Troops);
        bool CanCarry(FleetRow fleet) => fleet.Ships * 500 >= load;
        int Arrival(int ready) => Math.Max(Math.Max(armyTurns, releaseTurns), ready) + crossingTurns;
        int buildReady = FleetLead + Rounds(ports[0].Distance, FleetPace) + 1;
        var usual = idle.FirstOrDefault();
        // A small carrier can still ferry part of the army. Allow for that trip rather than assume it never lands.
        int waitReady = usual.Time is { } time
            ? Math.Max(releaseTurns, time.Build) + time.Position : releaseTurns + buildReady;
        int waitArrival = Arrival(waitReady) + (usual.Fleet is not null && !CanCarry(usual.Fleet) ? crossingTurns : 0);
        var reuse = idle.Where(f => CanCarry(f.Fleet)).OrderBy(f => f.Time!.Value.Ready).FirstOrDefault();

        // Ready times include mobilization and sailing. Charge new orders for build and one quarter of upkeep.
        double reuseValue = reuse.Time is { } reusable ? (waitArrival - Arrival(reusable.Ready)) * CouncilCitiesPerRound : 0;
        int ships = Math.Clamp(Rounds(load, 500), 20, 100);
        int purchase = ships * 13;
        double buildCost = purchase / CouncilTalentsPerCity * (0.25 + Math.Clamp(1 - spare / 4000.0, 0, 1));
        double buildValue = spare < Math.Max(4000, 2 * purchase) ? 0
            : (waitArrival - Arrival(buildReady)) * CouncilCitiesPerRound - buildCost;
        if (Math.Max(reuseValue, buildValue) <= CouncilMargin)
        {
            CouncilEvent("passenger-fleet", "wait");
            return;
        }
        bool useExisting = reuseValue >= buildValue;
        if (useExisting) route.Fleet = reuse.Fleet!.Id;
        else
        {
            foreach (var port in ports)
            {
                int ready = FleetLead + Rounds(port.Distance, FleetPace) + 1;
                if ((waitArrival - Arrival(ready)) * CouncilCitiesPerRound - buildCost <= Math.Max(CouncilMargin, reuseValue))
                    break;
                var name = "f" + NewName();
                if (!Order("order-fleet", ("city_id", port.Town.Id), ("ships", ships), ("new_fleet_id", name))) continue;
                route.Fleet = name;
                ReadFleets();
                break;
            }
        }
        if (route.Fleet == null && reuseValue > CouncilMargin)
        {
            route.Fleet = reuse.Fleet!.Id;
            useExisting = true;
        }
        if (route.Fleet == null)
        {
            CouncilEvent("passenger-fleet", "refused");
            return;
        }
        if (!_routes.Contains(route)) _routes.Add(route);
        _passengerPreparation = new(route, army.Id, _turn + PassengerWindow);
        CouncilEvent("passenger-fleet", useExisting ? "reused" : "built", useExisting ? reuseValue : buildValue + buildCost,
            useExisting ? 0 : buildCost);
    }

    private (Shore To, (int Board, int Land, int Cost)? Crossing) PreferredFerryCrossing(
        Dictionary<int, Shore> shores, Shore from) =>
        shores.Values.Where(to => to.Id != from.Id && Wanted(shores, to.Id) > 0)
            .Select(to => (To: to, Worth: Worth(to) / (1 + _routes.Count(route => route.To == to.Id)), Crossing: Crossing(from.Id, to)))
            .Where(option => option.Crossing is not null && (_routes.All(route => route.To != option.To.Id) || option.To.RivalTowns > 20))
            .OrderByDescending(option => option.Worth / (1 + (option.Crossing!.Value.Cost / 60.0))).ThenBy(option => option.To.Id)
            .Select(option => (option.To, option.Crossing)).FirstOrDefault();

    private PassengerDemand? FindPassengerDemand(Dictionary<int, Shore> shores)
    {
        foreach (var from in shores.Values.Where(shore => shore.Stacks.Count >= 2 && shore.OwnTowns > 0)
            .OrderBy(shore => shore.RivalTowns).ThenBy(shore => shore.Id))
        {
            int localGoal = Math.Max(2, Math.Min(settings.Leftover, from.OwnTowns / 6));
            double recentPace = _councilGains.Count(gain => _map.Shores(Tile(gain.Town)).Contains(from.Id)) / 12.0;
            int releaseTurns = LeavesSoon(shores, from.Id) ? 0 :
                (int)Math.Ceiling(Math.Max(0, from.RivalTowns - localGoal) / Math.Max(recentPace, CouncilCitiesPerRound));
            if (releaseTurns > PassengerLead) continue;

            var existing = _routes.FirstOrDefault(r => r.From == from.Id && r.Board != r.Land && Wanted(shores, r.To) > 0
                && (!Hostilities(r.To) || shores[r.To].Stacks.Count >= 2));
            Route? route = existing;
            if (route == null)
            {
                var best = PreferredFerryCrossing(shores, from);
                if (best.Crossing is not { } lane || lane.Board == lane.Land
                    || (Hostilities(best.To.Id) && best.To.Stacks.Count < 2)) continue;
                route = new(from.Id, best.To.Id, lane.Board, lane.Land);
            }

            var march = _map.MarchTo(route.Board);
            var army = from.Stacks.Where(a => !_reserved.Contains(a.Id) && !_recruiters.Contains(a.Id)
                && march[a.Tile] <= 6 * PassengerLead && !Staging(a) && !Threatened(a.Tile, a)
                && !_fleets.Values.Any(f => f.CarriedArmyId == a.Id))
                .OrderBy(a => march[a.Tile]).ThenBy(a => a.Id, StringComparer.Ordinal).FirstOrDefault();
            if (army == null || Landing(route) < 0) continue;
            return new(route, army, Rounds(march[army.Tile], 6), releaseTurns,
                Math.Max(1, Rounds(_map.LaneTo(route.Land)[route.Board], FleetPace)));
        }
        return null;
    }

    private readonly record struct FleetTiming(int Build, int Position)
    {
        public int Ready => Build + Position;
    }

    private FleetTiming? FleetReadyIn(FleetRow fleet, int[] lane)
    {
        if (fleet.UnderConstruction)
        {
            if (fleet.BuildCityId is not { } city || !_cities.TryGetValue(city, out var port) || port.Owner != Me)
                return null;
            int launch = _map.Near(Tile(port)).Where(_map.IsSea).Select(tile => lane[tile]).DefaultIfEmpty(Geography.Far).Min();
            if (launch >= Geography.Far) return null;
            int age = _councilFleets.TryGetValue(fleet.Id, out var receipt) ? _turn - receipt.OrderedAt : 0;
            return new(Math.Max(1, FleetLead - age), Rounds(launch, FleetPace) + 1);
        }
        int tile = _map.At(fleet.X, fleet.Y);
        var distance = _map.IsSea(tile) ? lane[tile] :
            _map.Near(tile).Where(_map.IsSea).Select(near => lane[near]).DefaultIfEmpty(Geography.Far).Min();
        if (distance >= Geography.Far) return null;
        bool service = fleet.ConditionPercent < 85 || fleet.SupplyTons < fleet.Ships * (1 + Rounds(distance, FleetPace));
        if (service && !_map.Near(tile).Any(p => _townAt.GetValueOrDefault(p)?.Owner == Me)) return null;
        return new(0, Rounds(distance, FleetPace) + (service ? 1 : 0));
    }

    private static int Rounds(int distance, int pace) => (distance + pace - 1) / pace;
}
