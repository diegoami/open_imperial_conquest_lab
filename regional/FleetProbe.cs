using System.Text.Json.Nodes;

namespace IC2.Experiments;

public sealed partial class Strategist
{
    private readonly Dictionary<string, FleetTrip> _fleetTrips = [];
    private readonly HashSet<(string Army, int From, int To)> _fleetTripKeys = [];
    private readonly Dictionary<string, int> _fleetOrders = [];
    private readonly HashSet<string> _fleetBoarded = [];
    private readonly HashSet<string> _fleetGone = [];
    private readonly List<(int Turn, int Tile)> _fleetGains = [];
    private HashSet<string> _fleetHeld = [];
    private (Route Lane, int Delay)? _fleetForecast;
    private static bool ObserveFleets => Environment.GetEnvironmentVariable("LAB_FLEET_RECEIPTS") == "true";
    private sealed record FleetTrip(string Army, Route Route, string Town);

    private void FleetLog(string subject, string fact) => Console.Error.WriteLine($"fleetprobe,{_turn},{subject},{fact}");

    // Common prospective demand, measured before the native policy's idle-ship or strait decision.
    private void FleetProbeForecast()
    {
        if (!ObserveFleets) return;
        _fleetForecast = null;
        var homes = Homes.ToArray();
        foreach (var town in homes)
            if (_fleetHeld.Count > 0 && !_fleetHeld.Contains(town.Id))
                _fleetGains.Add((_turn, Tile(town)));
        _fleetHeld = homes.Select(town => town.Id).ToHashSet(StringComparer.Ordinal);
        _fleetGains.RemoveAll(gain => _turn - gain.Turn >= 12);
        if (!Guard || Spare < 4000 || Unity < settings.HoldUnity || homes.Length < 8 || _turn > 460) return;
        var shores = Shores();
        int Work(Shore shore) => shore.RivalTowns - Math.Max(2, Math.Min(settings.Leftover, shore.OwnTowns / 6));
        var from = shores.Values.Where(shore => shore.Stacks.Count >= 2 && !LeavesSoon(shores, shore.Id)
                && _routes.All(r => r.From != shore.Id) && _missions.All(mission => mission.Route?.From != shore.Id))
            .OrderBy(Work).ThenBy(shore => shore.Id).FirstOrDefault();
        if (from is null) return;
        var share = from.Stacks.Count / (double)shores.Values.Sum(s => s.Stacks.Count);
        var pace = _fleetGains.Count(gain => _map.Shores(gain.Tile).Contains(from.Id)) / 12.0;
        var delay = Work(from) / Math.Max(pace, 0.127 * share);
        if (delay is <= 0 or > 22) return;
        var destination = shores.Values.Where(to => to.Id != from.Id && Wanted(shores, to.Id) > 0
                && _routes.All(r => r.To != to.Id) && (to.OwnTowns > 0 || !Hostilities(to.Id)))
            .OrderByDescending(to => to.RivalTowns).ThenBy(to => to.Id).FirstOrDefault();
        if (destination is null || Crossing(from.Id, destination) is not { } lane || lane.Board == lane.Land) return;
        _fleetForecast = (new(from.Id, destination.Id, lane.Board, lane.Land), (int)Math.Ceiling(delay));
    }

    private void FleetProbeDemand()
    {
        if (!ObserveFleets) return;
        var aboard = _fleets.Values.Select(fleet => fleet.CarriedArmyId).OfType<string>().ToHashSet();
        foreach (var trip in _fleetTrips.Values.ToArray())
            if (!aboard.Contains(trip.Army) && (!_armies.TryGetValue(trip.Army, out var army)
                || army.Nation != Me || Landmass(army) != trip.Route.From || _cities[trip.Town].Owner == Me))
                CloseFleetTrip(trip, "abandoned");

        var shores = Shores();
        var considered = new HashSet<string>();
        foreach (var route in _routes)
            Consider(route, 0);
        if (_fleetForecast is { } forecast && _routes.All(route => route.From != forecast.Lane.From)
            && _missions.All(mission => mission.Route?.From != forecast.Lane.From))
            Consider(forecast.Lane, forecast.Delay);

        void Consider(Route route, int delay)
        {
            if (route.Board == route.Land || !shores.TryGetValue(route.From, out var from)
                || Wanted(shores, route.To) == 0 || Landing(route) < 0) return;
            var march = _map.MarchTo(route.Board);
            IEnumerable<Stack> choices = delay == 0 ? Passengers(route, shores)
                : from.Stacks.OrderBy(a => march[a.Tile]).ThenBy(a => a.Id, StringComparer.Ordinal);
            var army = choices.FirstOrDefault(a => !_reserved.Contains(a.Id) && !_recruiters.Contains(a.Id)
                && _missions.All(mission => mission.Stack != a.Id) && !Staging(a) && !Threatened(a.Tile, a)
                && march[a.Tile] < Geography.Far && !considered.Contains(a.Id));
            if (army is null) return;
            var goal = _cities.Values.Where(t => t.Owner != Me && _map.Shores(Tile(t)).Contains(route.To))
                .OrderBy(t => _map.Distance(Tile(t), route.Land)).ThenBy(t => t.Id, StringComparer.Ordinal).FirstOrDefault();
            if (goal is null) return;
            considered.Add(army.Id);
            if (_fleetTrips.ContainsKey(army.Id) || !_fleetTripKeys.Add((army.Id, route.From, route.To))) return;
            _fleetTrips.Add(army.Id, new(army.Id, route, goal.Id));
            FleetLog(army.Id, $"start,{route.From},{route.To},{route.Board},{route.Land},{goal.Id},{delay}");
        }
    }

    private void CloseFleetTrip(FleetTrip trip, string fact)
    {
        _fleetTrips.Remove(trip.Army);
        FleetLog(trip.Army, fact);
    }

    private bool FleetExpense(string verb) => ObserveFleets && verb is ("order-fleet" or "repair-fleet" or "buy-fleet-supply");

    private void FleetProbeOrder(string verb, JsonObject args, bool accepted, int treasury)
    {
        if (!accepted || !ObserveFleets) return;
        if (FleetExpense(verb))
            FleetLog("expense", $"{verb},{treasury - Status().You.Treasury}");
        if (verb == "order-fleet")
        {
            var id = args["new_fleet_id"]!.ToString();
            _fleetOrders[id] = _turn;
            FleetLog("choice", "ordered," + id);
        }
        if (verb == "embark-army" && args["fleet_id"] is { } embarked)
        {
            var id = embarked.ToString();
            if (_fleetOrders.TryGetValue(id, out int turn) && _fleetBoarded.Add(id))
                FleetLog("choice", $"first-boarding,{id},{_turn - turn}");
        }
        if (verb != "disembark-army" || !_fleetTrips.TryGetValue(args["army_id"]!.ToString(), out var trip)) return;
        int tile = _map.At(args["x"]!.GetValue<int>(), args["y"]!.GetValue<int>());
        CloseFleetTrip(trip, _map.Landmass(tile) == trip.Route.To ? "landed" : "abandoned");
    }

    private void FleetProbeTurnEnd()
    {
        if (!ObserveFleets) return;
        var fleets = _seat.Reads.Fleets(_seat.Token, Me);
        var ids = fleets.Select(fleet => fleet.Id).ToHashSet(StringComparer.Ordinal);
        foreach (var id in _fleetOrders.Keys)
            if (!ids.Contains(id) && _fleetGone.Add(id))
                FleetLog("choice", _fleetBoarded.Contains(id) ? "gone-after-boarding," + id : "gone-before-boarding," + id);
        foreach (var trip in _fleetTrips.Values)
        {
            if (!_armies.TryGetValue(trip.Army, out var army) || _map.Distance(army.Tile, trip.Route.Board) > 1
                || fleets.Any(fleet => fleet.CarriedArmyId == trip.Army)) continue;
            var route = _routes.FirstOrDefault(r => r.Board == trip.Route.Board && r.To == trip.Route.To);
            var ship = fleets.FirstOrDefault(fleet => fleet.Id == route?.Fleet);
            var reason = ship == null ? "unassigned" : ship.UnderConstruction ? "construction"
                : ship.CarriedArmyId != null ? "occupied"
                : ship.ConditionPercent < 85 ? "repair" : ship.SupplyTons < ship.Ships ? "supply"
                : _map.At(ship.X, ship.Y) != trip.Route.Board ? "position" : "other";
            FleetLog(trip.Army, "wait," + reason);
        }
    }
}
