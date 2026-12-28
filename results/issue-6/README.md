# Which parts of Guard save armies?

[Issue 6](https://github.com/diegoami/open_imperial_conquest_lab/issues/6) · [Frozen grid](../../experiments/issue-6.json) · [Previous trial](../issue-4/README.md)

## Plan before play

In issue 4, local payments lost 2,887 armies in field battles and Guard lost 2,491, counting both sides of the initiative. Guard saved 396 armies in total despite 52 extra losses on attack. A protection rule is useful if it avoids unnecessary destruction while maintaining campaign results. The owner prefers Guard when campaign results hold up.

Run a fixed replication of Guard versus local payments. Use 40 new seeds each for Media, Seleucid, Ptolemaic, Carthage, Rome and Macedonia. Each nation and seed plays all eight combinations of the switches below, for 1,920 campaigns. Keep the same engine, activation thresholds, town-only payments, human-equivalent privileges, player reports, Focus v3, formula for other nations and repeated interrupted turns as issue 4. No tuning on this grid.

* **Recruiter protection** can interrupt a threatened party hiring mercenaries.
* **Ferry protection** can interrupt exposed armies assigned to a crossing.
* **Siege projection** can veto a position based on the projected army after the siege.

Local has all three off. Guard has all three on. Missions enables both forms of mission protection. Each other arm is named after its enabled switches. Immediate joining and counterattack settings are identical whenever a mission is interrupted.

## Decision and measurements

The primary comparison is full Guard versus local. Predict fewer armies destroyed per 100 campaign rounds across attacks and defences combined. Divide the total losses by total rounds and multiply by 100. Also report raw totals and field casualties. This counts destruction in field battles and excludes desertion, mergers and naval losses. Verify the complete grid, all wins from orders, and the player-information profile before any verdict.

Apply [the lab rule](../../RULES.md) to wins, lost seats and mean cities. Prefer better preservation when campaign results hold. Review near wins, offensive losses and nation-level harm, with particular attention to Rome and Media. The observed preference does not waive the campaign check. No automatic live promotion.

Estimate each switch's effect by comparing on and off at fixed values of the other two, averaging within nation-seed first. Report all two- and three-switch interactions using the sign-product contrasts, with one standard error over the 240 matched observations. The six partial policies are diagnostic. Confirm any newly selected combination on fresh seeds before adopting it.

Predict that mission protection reduces losses and siege caution can delay expansion. Check mission interventions and siege vetoes, city counts at rounds 100 and 200 with terminal counts carried forward, and unpopularity, debt and conquest. Count forced captures and defections throughout all campaigns. A cascade is a subset of defections. Failure to intervene in a safe situation is appropriate. A surviving army that repeatedly abandons safe objectives at a campaign cost fails review.
