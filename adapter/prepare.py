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
    "        ObserveDefence();\n        _held = [.. Homes",
)
edit(d + "Strategist.cs", "            var kind = NextKind();", "            var kind = StandingRecruitKind();")
edit(
    d + "Strategist.cs",
    'if (kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))',
    'if (!_policy.heavyInfantrySchedule && kind == "heavy_infantry" && Left() < cost * (settings.Quality ? 1 : 2))',
)
edit(d + "Strategist.cs", "        var towns = RecruitingTowns();",
     """        if (_policy.observeRecruitment && _recruited == 0) CheckTraining();
        var towns = RecruitingTowns();""")
edit(d + "Strategist.cs", """            if (Left() < cost + (ahead * Kinds[kind].Size / 200 * Kinds[kind].Pay) || !Order("recruit-standing", ("city_id", towns[_recruited / 20 % towns.Count].Id), ("unit_type_id", kind), ("troops", Kinds[kind].Size)))
            {
                break;
            }

            _money -= cost;
            bills += Kinds[kind].Size / 200 * Kinds[kind].Pay;
            _recruited++;""",
    """            var trained = TrainSlot(kind, _archerSlots, _policy.fourthArcher, Left(), ahead,
                (unit, men) => Order("recruit-standing", ("city_id", towns[_recruited / 20 % towns.Count].Id),
                    ("unit_type_id", unit), ("troops", men)));
            if (_policy.observeRecruitment && kind == "archers" && _archerSlots % 4 == 3)
            {
                Console.Error.WriteLine($"measure,{_turn},opportunities,1");
                Console.Error.WriteLine($"measure,{_turn},{trained.Result},1");
                if (trained.Result == "replaced")
                    Console.Error.WriteLine($"measure,{_turn},replacementMen,{trained.Men}");
                else if (trained.Men > 0 && _policy.fourthArcher != 0)
                    Console.Error.WriteLine($"measure,{_turn},fallbackTrained,1");
            }
            if (trained.Men == 0) break;
            if (kind == "archers") _archerSlots++;
            _money -= trained.Cost;
            bills += trained.Pay;
            _recruited++;
            if (_policy.observeRecruitment)
            {
                Console.Error.WriteLine($"training,{_turn},{trained.Kind},{trained.Men},{trained.Cost}");
                Console.Error.WriteLine($"measure,{_turn},quarterlyPayOrdered,{trained.Pay}");
                Console.Error.WriteLine($"measure,{_turn},men-{trained.Kind}-{trained.Men},{trained.Men}");
            }""")
edit(d + "Strategist.cs",
     '            Order("mobilize", ("slot", slot.SlotIndex), ("new_army_id", NewName()));',
     """            var released = Order("mobilize", ("slot", slot.SlotIndex), ("new_army_id", NewName()));
            if (_policy.observeRecruitment)
            {
                var tag = released ? "mobilized" : "releaseRefused";
                Console.Error.WriteLine($"measure,{_turn},{tag}-{slot.UnitTypeId}-{slot.Troops},{slot.Troops}");
            }""")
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
        var outcome = _seat.Order(verb, json);""",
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
