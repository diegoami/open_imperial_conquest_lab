using System.Text.Json;
using IC2.Engine.Battle.Tactical.General;
using IC2.Engine.Core;
using IC2.Engine.Model;
using IC2.Engine.Presentation;
using IC2.Engine.Victory;
using IC2.Host.Campaigns;
using IC2.Host.Observation;

namespace IC2.Experiments;

internal static class OpeningProbe
{
    internal static int Run(Options options)
    {
        string catalog = Path.Combine(Identity.Root, "web/IC2.Web/wwwroot/data/campaign-catalog.json");
        using var document = JsonDocument.Parse(File.ReadAllText(catalog));
        using var output = new StreamWriter(new FileStream(options.Need("out"), FileMode.CreateNew));
        foreach (var choice in document.RootElement.GetProperty("campaigns").EnumerateArray())
        {
            string id = choice.GetProperty("id").GetString()!;
            var resolved = Runner.Resolve(id);
            var (world, rules, scenario) = (resolved.World, resolved.Ruleset, resolved.Scenario);
            var advertised = choice.GetProperty("seats").EnumerateArray().Select(s => s.GetProperty("id").GetString()!).ToArray();
            var observer = scenario with { Seats = ValueList.From(scenario.Seats.Select(s => s with { Control = SeatControl.Ai })) };
            var initial = new GameSession(world, rules, observer);
            var legal = scenario.Seats.Where(s => initial.State.NationById(s.Nation) is { Eliminated: false, IsBarbarian: false })
                .Select(s => s.Nation).ToArray();
            var baseNation = legal.First();
            var access = Reads(initial, baseNation);
            var maps = new Geography(access, "", access.CityTable("", new CityQuery(Compact: true)).Rows!.Select(CityFact.Parse));
            output.WriteLine(Json.Compact(new
            {
                kind = "scenario", id, rules = rules.Id, world = world.Id, seed = scenario.RandomSeed,
                advertised, legal, turnLimit = scenario.TurnLimit ?? rules.Victory.DefaultTurnLimit,
                endYear = rules.Victory.HardEndYearBc, victory = scenario.Victory.Type.ToString(), scenario.Victory.Goal,
                roundStart = initial.State.Calendar.TurnIndex, yearStart = initial.State.Calendar.YearBc,
                cities = initial.State.Cities.Count, maps.Width, maps.Height, maps.Landmasses,
                townsWithoutShore = initial.State.Cities.Count(c => !maps.Shores(maps.At(c.X, c.Y)).Any()),
                templates = world.MercenaryTemplates?.Count ?? 0,
                initialMercenaryOffers = initial.State.MercenaryPool.Count(m => m.Troops > 0),
                units = rules.UnitTypes.Select(u => u.Id).ToArray(),
                recruitmentSlots = rules.Recruitment.MaxSlots,
                humanHireRange = rules.Recruitment.MercenaryHireRangeHumanSeat,
                inputs = Identity.Inputs(id, world.Id, rules.Id),
            }));
            foreach (string seat in advertised)
            {
                if (!legal.Contains(seat))
                {
                    output.WriteLine(Json.Compact(new { kind = "seat", id, seat, status = "unavailable" }));
                    continue;
                }
                output.WriteLine(Json.Compact(Inspect(resolved, observer, seat, scenario.RandomSeed)));
            }
        }
        var italy = Runner.Resolve("italy-500bc");
        var watch = italy.Scenario with
        { Seats = ValueList.From(italy.Scenario.Seats.Select(s => s with { Control = SeatControl.Ai })) };
        output.WriteLine(Json.Compact(Inspect(italy, watch, "rome", 500, kind: "fixture")));
        return 0;
    }

    private static object Inspect(IC2.Engine.Serialization.ResolvedScenario resolved, Scenario observer,
        string seat, ulong seed, string kind = "seat")
    {
        var (world, rules, scenario) = (resolved.World, resolved.Ruleset, resolved.Scenario);
        var normal = new GameSession(world, rules, scenario, seed, seat, humanBattles: HumanBattleMode.Instant);
        var tactical = new GameSession(world, rules, scenario, seed, seat, humanBattles: HumanBattleMode.Tactical);
        var formula = AtFirstTurn(false);
        var focus = AtFirstTurn(true);
        var before = focus.Session.State.NationById(seat)!;
        var snapshot = Snapshot(focus.Session);
        var view = ReadViews.Nation(snapshot, seat)!;
        var allowed = focus.Session.State.Cities.Where(c => c.Owner == seat)
            .Select(c => PlanViews.CityOrders(snapshot, seat, c.Id).Value)
            .Where(o => o is not null).SelectMany(o => o!.Recruit)
            .Where(q => q.Refusal is null && q.MaxTroops > 0)
            .Select(q => q.UnitTypeId).Distinct(StringComparer.Ordinal).Order(StringComparer.Ordinal).ToArray();
        var openBattle = tactical.OpenTacticalBattle;
        var openingPair = openBattle is null ? null : $"{openBattle.AttackerArmyId}/{openBattle.DefenderArmyId}";
        var formulaHash = GameStateHash.Compute(formula.Session.State);
        var normalHash = GameStateHash.Compute(normal.State);
        return new
        {
            kind, id = scenario.Id, seat, seed, status = focus.Session.State.ActiveNationId == seat &&
                !focus.Session.IsGameOver && before.Control == SeatControl.Human ? "ready" : "ended-before-turn",
            cities = focus.Session.State.CountCitiesOwnedBy(seat), initialCities = world.Cities.Count(c => c.Owner == seat),
            treasury = before.Treasury, unity = before.Unity, firstRound = focus.Session.State.Calendar.TurnIndex,
            initialTurn = focus.Steps == 0 ? seat : focus.First,
            fieldAttacksBeforeTurn = focus.Battles, normalTacticalPause = openBattle is not null,
            normalFirstAttack = openingPair, focusFirstAttack = focus.FirstBattle,
            firstAttackAgrees = openingPair == focus.FirstBattle,
            formulaParity = formulaHash == normalHash,
            focusMatchesFormula = GameStateHash.Compute(focus.Session.State) == formulaHash,
            focusHash = GameStateHash.Compute(focus.Session.State), normalHash, formulaHash,
            armyCount = focus.Session.State.Armies.Count(a => a.Nation == seat),
            mercenaryTroops = focus.Session.State.Armies.Where(a => a.Nation == seat).SelectMany(a => a.Units)
                .Where(u => u.IsMercenary).Sum(u => u.Troops),
            availableOffers = view.Mercenaries.Count, debtLimit = view.DebtLimit, availableStandingTypes = allowed
        };

        (GameSession Session, int Steps, int Battles, string First, string? FirstBattle) AtFirstTurn(bool focused)
        {
            var watch = new GameSession(world, rules, observer, seed)
            {
                ComputerBattles = ComputerBattleMode.Formula, RepeatInterruptedTurn = true,
                ObserverTacticalBattles = focused, StrategistTacticalPolicy = focused ? new FocusV3(true) : null,
            };
            watch.SetObserverStrategist(seat, _ => throw new InvalidOperationException("The opening audit does not play the seat."));
            var first = watch.State.ActiveNationId;
            int steps = 0, battles = 0;
            string? firstBattle = null;
            while (watch.State.ActiveNationId != seat && !watch.IsGameOver)
            {
                if (++steps > 4 * observer.Seats.Count)
                    throw new InvalidOperationException($"Opening did not reach {scenario.Id}/{seat}.");
                var result = watch.Submit("observer-step");
                battles += result.ObserverBattles.Count;
                if (firstBattle is null && result.ObserverBattles.FirstOrDefault()?.Report is { } report)
                    firstBattle = report.WinnerSide == 0 ? $"{report.WinnerArmyId}/{report.LoserArmyId}"
                        : $"{report.LoserArmyId}/{report.WinnerArmyId}";
            }
            return (watch, steps, battles, first, firstBattle);
        }
    }

    private static StrategistReads Reads(GameSession session, string seat)
    {
        var snapshot = Snapshot(session);
        return new StrategistReads(() => snapshot, seat, playerReports: true);
    }

    private static CampaignSnapshot Snapshot(GameSession session) =>
        new("opening-audit", 0, session.State, session.World, session.Ruleset, session.State.ActiveNationId,
            session.IsGameOver, null, new Dictionary<string, PendingPeaceOffer>(), null,
            new Dictionary<string, SeatState>());
}
