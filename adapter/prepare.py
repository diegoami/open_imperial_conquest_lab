"""Install the instrumented adapter in an exported game tree only."""

from pathlib import Path
import shutil
import sys

root = Path(sys.argv[1])
if (root / ".git").exists():
    raise ValueError("Use a disposable archive")


def edit(file, old, new):
    p = root / file
    s = p.read_text()
    if s.count(old) != 1:
        raise ValueError((file, old))
    p.write_text(s.replace(old, new))


d = "src/IC2.Strategist/"
shutil.copyfile(Path(__file__).with_name("Frontier.cs"), root / d / "Frontier.cs")
edit(
    d + "Strategist.cs",
    "        _held = [.. Homes",
    "        PayOnTownVisits();\n        ObserveCouncilTurnEnd();\n        ObserveDefence();\n        _held = [.. Homes",
)
edit(d + "Strategist.cs", "        var rate = high ? 40 : 10;", "        var rate = CouncilTaxRate(high ? 40 : 10);")
edit(d + "Ferries.cs", "        PlanRoutes();", "        PlanPassengerFleet();\n        PlanRoutes();\n        CouncilPrepareFleet();")
edit(d + "Ferries.cs", "            Man(route);", "            Man(route);\n            ObserveCouncilRoute(route);")
edit(d + "Ferries.cs", """var best = shores.Values.Where(to => to.Id != from.Id && Wanted(shores, to.Id) > 0)
                    .Select(to => (To: to, Worth: Worth(to) / (1 + _routes.Count(route => route.To == to.Id)), Crossing: Crossing(from.Id, to)))
                    .Where(option => option.Crossing is not null && (_routes.All(route => route.To != option.To.Id) || option.To.RivalTowns > 20))
                    .OrderByDescending(option => option.Worth / (1 + (option.Crossing!.Value.Cost / 60.0))).ThenBy(option => option.To.Id).FirstOrDefault();""",
     "var best = PreferredFerryCrossing(shores, from);")

edit(d + "Ferries.cs", "|| (!LeavesSoon(shores, route.From)", "|| (!KeepsPreparation(route) && !LeavesSoon(shores, route.From)")
edit(d + "Ferries.cs", "return stacks.OrderBy(army => !_following.Contains(army.Id))", """var passenger = PreparedPassenger(route);
        return stacks.OrderBy(army => !_following.Contains(army.Id)).ThenBy(army => army.Id != passenger)""")

edit(d + "March.cs", "        var train = IsTrain(army);\n        var choices", "        if (CouncilDefend(army, reach)) return;\n\n        var train = IsTrain(army);\n        var choices")
edit(
    d + "Strategist.cs",
    """            var due = _seat.Reads.Force(_seat.Token, army.Id)!.Units.Where(unit => unit.Mercenary)
                .Sum(unit => unit.Troops / 200 * Kinds[unit.UnitTypeId].Pay * unit.Quality / 5);""",
    "            var due = MercenaryQuarterlyPay(_seat.Reads.Force(_seat.Token, army.Id)!.Units);",
)
edit(d + "Strategist.cs", "            var kind = NextKind();", "            var kind = StandingRecruitKind();")
edit(
    d + "Strategist.cs",
    'if (kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))',
    'if (!_policy.heavyInfantrySchedule && kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))',
)
edit(
    d + "Strategist.cs",
    "        var free = 40 - _seat.Reads.Nation(_seat.Token, Me)!.Training.Count;\n        for (var i = 0; i < free; i++)",
    """        var free = 40 - _seat.Reads.Nation(_seat.Token, Me)!.Training.Count;
        int population = _policy.budgetAwareRecruitment ? Homes.Sum(home => home.People) : 0;
        for (var i = 0; i < free; i++)""",
)
edit(
    d + "Strategist.cs",
    """            var kind = StandingRecruitKind();
            var cost = Kinds[kind].Size / 200 * Kinds[kind].Price;
            if (settings.Quality && kind == "light_infantry")
            {
                kind = "heavy_infantry";
                cost = Kinds[kind].Size / 200 * Kinds[kind].Price;
            }

            if (settings.Quality && kind == "heavy_infantry" && Left() < cost && Mine.Sum(army => army.Troops) >= 25_000)
            {
                break; // it saves
            }

            if (!_policy.heavyInfantrySchedule && kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))
            {
                kind = "light_infantry";
                cost = Kinds[kind].Size / 200 * Kinds[kind].Price;
            }

            if (Left() < cost + (ahead * Kinds[kind].Size / 200 * Kinds[kind].Pay) || !Order("recruit-standing", ("city_id", towns[_recruited / 20 % towns.Count].Id), ("unit_type_id", kind), ("troops", Kinds[kind].Size)))
            {
                break;
            }

            _money -= cost;
            bills += Kinds[kind].Size / 200 * Kinds[kind].Pay;
            _recruited++;""",
    """            string city = towns[_recruited / 20 % towns.Count].Id;
            StandingOrder order;
            if (_policy.budgetAwareRecruitment)
            {
                if (!TryBudgetStandingOrder(city, Left(), ahead, bills, population, out order)) break;
            }
            else
            {
                var kind = StandingRecruitKind();
                var cost = Kinds[kind].Size / 200 * Kinds[kind].Price;
                if (settings.Quality && kind == "light_infantry")
                {
                    kind = "heavy_infantry";
                    cost = Kinds[kind].Size / 200 * Kinds[kind].Price;
                }

                if (settings.Quality && kind == "heavy_infantry" && Left() < cost && Mine.Sum(army => army.Troops) >= 25_000)
                    break;

                if (!_policy.heavyInfantrySchedule && kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))
                    kind = "light_infantry";

                order = new StandingOrder(kind, Kinds[kind].Size);
                if (!TryStandingOrder(city, ref order, Left(), ahead)) break;
            }

            _money -= order.Price;
            bills += order.QuarterlyPay;
            _recruited++;
            if (_policy.observeRecruitment)
                Console.Error.WriteLine($"training,{_turn},{order.Kind},{order.Troops},{order.Price},{order.QuarterlyPay}");""",
)
edit(
    d + "Strategist.cs",
    '            Order("mobilize", ("slot", slot.SlotIndex), ("new_army_id", NewName()));',
    """            if (Order("mobilize", ("slot", slot.SlotIndex), ("new_army_id", NewName())) && _policy.observeRecruitment)
                Console.Error.WriteLine($"mobilized,{_turn},{slot.UnitTypeId},{slot.Troops}");""",
)
edit(
    d + "Strategist.cs",
    "                _hired += offer.Troops;",
    """                if (_policy.observeRecruitment)
                    Console.Error.WriteLine($"hiring,{_turn},{offer.UnitTypeId}");
                _hired += offer.Troops;""",
)
edit(
    d + "Strategist.cs",
    "        var outcome = _seat.Order(verb, json);",
    """        if (verb == "transfer-money" && json["via_fleet_id"] == null &&
            json["unit_id"] is JsonNode id && !TownInReach(id.ToString()))
        {
            Console.Error.WriteLine($"outside,{_turn},{id},{json["amount"]}");
            if (_policy.localPayments) return false;
        }
        bool fleetExpense = _policy.observePassengerFleet && verb is ("order-fleet" or "buy-fleet-supply" or "repair-fleet");
        int beforeFleetOrder = fleetExpense ? Status().You.Treasury : 0;
        var outcome = _seat.Order(verb, json);
        if (fleetExpense && outcome.Accepted)
            Console.Error.WriteLine($"fleet-expense,{_turn},{verb},{beforeFleetOrder - Status().You.Treasury}");
        ObserveCouncilOrder(verb, json, outcome.Accepted);
        if (_policy.budgetAwareRecruitment && verb == "recruit-standing" && outcome.Code == "recruitment.mobilization-at-cap")
        {
            _lastRecruitmentCapTurn = _turn;
            StandingEvent("budget-cap-refused");
        }""",
)
edit(
    d + "Recruiters.cs",
    "                GoRound(army);",
    '                if (!Interrupt(army,"hire")) GoRound(army);',
)
edit(
    d + "Ferries.cs",
    "            _boarding.Add(army.Id);",
    """            if (Interrupt(army,"ferry")) return;
            _boarding.Add(army.Id);""",
)
edit(
    d + "March.cs",
    "        if (FocusPlanning && Regroup(army, reach))",
    """        if (RecoverFieldArmy(army)) return;

        if (FocusPlanning && Regroup(army, reach))""",
)
edit(
    d + "March.cs",
    "        var safe = ready.Where",
    """        int removed = ready.RemoveAll(x => ProjectedDanger(army,town,x.Key));
        if (removed > 0 && ready.Count == 0)
        {
            Console.Error.WriteLine($"decision,{_turn},{army.Id},siege,veto");
            return false;
        }
        var safe = ready.Where""",
)
edit(
    "src/IC2.Engine/Economy/QuarterlyEconomySystem.cs",
    "            var billed = MercenaryDesertion.BillArmy(army, ruleset);",
    """            var billed = MercenaryDesertion.BillArmy(army, ruleset);
            if (billed.DesertedUnitCount > 0 && army.Nation == Environment.GetEnvironmentVariable("LAB_NATION"))
                Console.Error.WriteLine($"desert,{state.Calendar.TurnIndex},{army.Id},{army.TotalTroops-(billed.Army?.TotalTroops??0)}");""",
)
edit(
    "tools/Experiments/ObserverStrategistRun.cs",
    '            var turn = session.Submit("observer-step");',
    """            var turn = session.Submit("observer-step");
            foreach (var b in turn.ObserverBattles)
            {
                var r = b.Report;
                bool won = r.WinnerNationId == nation;
                if (!won && r.LoserNationId != nation) continue;
                var own = won ? r.WinnerArmyId : r.LoserArmyId;
                var enemy = won ? r.LoserArmyId : r.WinnerArmyId;
                int before = b.AtAttack.ArmyById(own)!.TotalTroops;
                int after = b.After.ArmyById(own)?.TotalTroops ?? 0;
                Console.Error.WriteLine($"field,{round},{own},{enemy},{state.ActiveNationId==nation},{before-after},{after==0}");
            }""",
)

edit(
    "tools/Experiments/ObserverStrategistRun.cs",
    "            engine = Identity.Engine(),",
    """            labPolicy = Environment.GetEnvironmentVariable("LAB_POLICY"),
            engine = Identity.Engine(),""",
)

# Post-decision audit only. Count transfers out of the seat, including repeat losses.
edit(
    "src/IC2.Engine/Presentation/GameSession.cs",
    "        var (reason, conqueror) = classified ?? FallReasonOf(fallen);",
    """        var (reason, conqueror) = classified ?? FallReasonOf(fallen);
        if (fallen.Id == ObserverStrategistNationId)
            Console.Error.WriteLine($"fall,{State.Calendar.TurnIndex},{reason}");""",
)
capture = "src/IC2.Engine/Cities/Capture/CityCaptureResolver.cs"
for event, kind in (("CityFallsToNation", "storm"), ("CityDefectsToNation", "defection")):
    marker = f"        events.Publish(new {event}(city.Name, oldOwner.Name, newOwner.Name));"
    edit(capture, marker, '''        if (oldOwner.Id == Environment.GetEnvironmentVariable("LAB_NATION"))
            Console.Error.WriteLine($"town,{state.Calendar.TurnIndex},''' + kind + '''");
''' + marker)
marker = "                currentState = Defect(currentState, currentCandidate.Id, newOwnerId, ruleset, events);"
edit(capture, marker, '''                if (oldOwnerId == Environment.GetEnvironmentVariable("LAB_NATION"))
                    Console.Error.WriteLine($"town,{state.Calendar.TurnIndex},cascade");
''' + marker)
