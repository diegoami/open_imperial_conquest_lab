namespace IC2.Experiments;

public sealed partial class Strategist
{
    private void RegionalTownPay()
    {
        bool enabled = Environment.GetEnvironmentVariable("LAB_REGIONAL_POLICY") == "early-pay";
        var treasury = Status().You.Treasury;
        foreach (var army in Mine)
        {
            if (army.Money >= 1000 || !TownInReach(army.Id)) continue;
            int wages = _seat.Reads.Force(_seat.Token, army.Id)!.Units.Where(unit => unit.Mercenary)
                .Sum(unit => unit.Troops / 200 * Kinds[unit.UnitTypeId].Pay * unit.Quality / 5);
            int amount = Math.Min(1000, wages + 20) - army.Money;
            if (wages <= 0 || amount <= 0) continue;
            Console.Error.WriteLine($"payprobe,{_turn},{army.Id},needed,{amount}");
            // This audit records national credit pressure separately from the army's purse.
            // Issue #15 tested the existing transfer command without an additional reserve check.
            if (treasury + Math.Min(0, Net) >= _floor && treasury - amount + Math.Min(0, Net) < _floor)
                Console.Error.WriteLine($"payprobe,{_turn},{army.Id},crosses-payroll-reserve,{amount}");
            if (!enabled) continue;
            bool accepted = Order("transfer-money", ("unit_id", army.Id), ("amount", amount));
            if (accepted) treasury = Status().You.Treasury;
            Console.Error.WriteLine($"payprobe,{_turn},{army.Id},{(accepted ? "accepted" : "refused")},{amount}");
        }
    }
}
