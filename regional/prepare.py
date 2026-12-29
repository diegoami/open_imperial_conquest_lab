"""Install regional receipts in a lab-owned checkout of the released source."""
from pathlib import Path
import shutil
import sys


def edit(path, old, new):
    contents = path.read_text()
    if contents.count(old) != 1:
        raise ValueError(f"{path.name}: expected one {old!r}")
    path.write_text(contents.replace(old, new))


def install(source):
    tools = source / "tools/Experiments"
    shutil.copyfile(Path(__file__).with_name("OpeningProbe.cs"), tools / "RegionalOpeningProbe.cs")
    edit(tools / "Program.cs", '                    "observe-strategist" =>',
         '                    "regional-openings" => OpeningProbe.Run(new Options(args[1..], "out")),\n'
         '                    "observe-strategist" =>')
    observer = tools / "ObserverStrategistRun.cs"
    edit(observer, "            engine = Identity.Engine(),", """            engine = Identity.Engine(),
            policy = "released",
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


if __name__ == "__main__":
    install(Path(sys.argv[1]))
