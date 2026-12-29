"""Install regional receipts in a lab-owned checkout of the released source."""
from pathlib import Path
import shutil
import sys


def edit(path, old, new):
    contents = path.read_text()
    if contents.count(old) != 1:
        raise ValueError(f"{path.name}: expected one {old!r}")
    path.write_text(contents.replace(old, new))


def install(source, fleet_receipts=False, early_pay=False):
    tools = source / "tools/Experiments"
    shutil.copyfile(Path(__file__).with_name("OpeningProbe.cs"), tools / "RegionalOpeningProbe.cs")
    edit(tools / "Program.cs", '                    "observe-strategist" =>',
         '                    "regional-openings" => OpeningProbe.Run(new Options(args[1..], "out")),\n'
         '                    "observe-strategist" =>')
    observer = tools / "ObserverStrategistRun.cs"
    edit(observer, "            engine = Identity.Engine(),", """            engine = Identity.Engine(),
            policy = Environment.GetEnvironmentVariable("LAB_REGIONAL_POLICY") ?? "released",
            world = resolved.World.Id, rules = resolved.Ruleset.Id,
            victory = scenario.Victory.Type.ToString(),
            turnLimit = scenario.TurnLimit ?? resolved.Ruleset.Victory.DefaultTurnLimit,
            endYear = resolved.Ruleset.Victory.HardEndYearBc,
            inputs = Identity.Inputs(scenario.Id, resolved.World.Id, resolved.Ruleset.Id),""")
    edit(observer, "        var fieldBattles = 0;", """        var fieldBattles = 0;
        SeatFall? fall = null;""")
    edit(observer, '                var report = Json.Compact(new', '''                var rivals = state.Nations.Where(other => other.Id != nation &&
                    state.Relations.Get(nation, other.Id) == session.Ruleset.Diplomacy.StateCodes.War).ToArray();
                var report = Json.Compact(new''')
    edit(observer, "                    winner = verdict.WinningNationId, orders, fieldBattles, finalStateHash", """                    winner = verdict.WinningNationId, orders, fieldBattles,
                    hostileTowns = rivals.Sum(other => state.CountCitiesOwnedBy(other.Id)),
                    wars = rivals.Length,
                    seatFall = fall?.Reason.ToString(), fallTreasury = fall?.EndTreasury,
                    finalStateHash""")
    edit(observer, '            var turn = session.Submit("observer-step");', '''            var turn = session.Submit("observer-step");
            fall ??= turn.SeatFalls.FirstOrDefault(e => e.NationId == nation);''')


    if early_pay:
        strategy = source / "src/IC2.Strategist"
        shutil.copyfile(Path(__file__).with_name("EarlyPayProbe.cs"), strategy / "LabEarlyPayProbe.cs")
        edit(strategy / "Strategist.cs", "        _held = [.. Homes.Select",
             "        RegionalTownPay();\n        _held = [.. Homes.Select")
        edit(strategy / "Strategist.cs", "                _hired += offer.Troops;", """                _hired += offer.Troops;
                Console.Error.WriteLine($"payprobe,{_turn},{army.Id},hired,{offer.Troops}");""")
        economy = source / "src/IC2.Engine/Economy/QuarterlyEconomySystem.cs"
        edit(economy, "            var billed = MercenaryDesertion.BillArmy(army, ruleset);",
             """            var billed = MercenaryDesertion.BillArmy(army, ruleset);
            if (billed.DesertedUnitCount > 0 && army.Nation == Environment.GetEnvironmentVariable("LAB_REGIONAL_NATION"))
                Console.Error.WriteLine($"payprobe,{state.Calendar.TurnIndex},{army.Id},deserted,{army.TotalTroops-(billed.Army?.TotalTroops??0)}");""")


    if fleet_receipts:
        install_fleet_receipts(source / "src/IC2.Strategist")


def install_fleet_receipts(strategy):
    shutil.copyfile(Path(__file__).with_name("FleetProbe.cs"), strategy / "LabFleetProbe.cs")
    front = strategy / "Strategist.cs"
    edit(front, "        Tax();", "        FleetProbeForecast();\n        Tax();")
    edit(front, "        _held = [.. Homes.Select", "        FleetProbeTurnEnd();\n        _held = [.. Homes.Select")
    edit(front, "        var outcome = _seat.Order(verb, json);", """        int treasury = FleetExpense(verb) ? Status().You.Treasury : 0;
        var outcome = _seat.Order(verb, json);
        FleetProbeOrder(verb, json, outcome.Accepted, treasury);""")
    edit(strategy / "Ferries.cs", "        PlanRoutes();", "        PlanRoutes();\n        FleetProbeDemand();")
    fleet = strategy / "FleetPreparation.cs"
    if fleet.is_file():
        edit(fleet, """        if (!NeedsLongCrossing(crossing.Board, crossing.Land, _seat.Reads.Fleets(_seat.Token, Me), assigned))
            return null;""", """        if (!NeedsLongCrossing(crossing.Board, crossing.Land, _seat.Reads.Fleets(_seat.Token, Me), assigned))
        {
            if (ObserveFleets) FleetLog("choice", crossing.Board == crossing.Land ? "skipped-strait" : "skipped-idle");
            return null;
        }""")
        edit(fleet, "        _preparedRoute = route;", """        if (ObserveFleets) FleetLog("choice", $"prepared,{route.Fleet}");
        _preparedRoute = route;""")


if __name__ == "__main__":
    install(Path(sys.argv[1]), "--fleets" in sys.argv[2:], "--early-pay" in sys.argv[2:])
