# Issue #7 · Two heavy infantry battalions per archer

[Experiment issue](https://github.com/diegoami/open_imperial_conquest_lab/issues/7) · [Frozen plan](../../experiments/issue-7.json) · [OpenIC2 development study](https://github.com/diegoami/OpenIC2/blob/claude/loyal-towns-1798407116/docs/army-mix.md)

## Verified result

**Keep current recruitment as the default.** The two-heavy-to-one-archer schedule won 28 more campaigns and reduced field army losses per round. It failed the lab's campaign check with 34 more lost seats and 16.14 fewer final cities per game. Ptolemaic, Seleucid and Carthage accounted for the net gain in wins. Seven of the eleven nations ended with fewer cities on average.

All 880 games match the frozen grid of 40 fresh pairs for each of the 11 nations. Every win replayed successfully, 35 for current recruitment and 63 for the candidate, over 329,602 replay steps. The published files match the workflow's collected artifact byte for byte. The run used lab commit `5fa90f60ce366376cfc2fc268d0fd6a61a5a97aa` and remake commit `5d153a74391c5d6099d90db4b591c0542db7ad42`. Both arms used local treasury payments, with Guard and recovery off. They shared the same hiring rules. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52217638911) · [Campaign and replay records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-7/52217638911-1/fixed)

| Outcome | Current recruitment | Two heavy infantry per archer |
|---|---:|---:|
| Wins | 35 | 63 |
| Near wins | 50 | 48 |
| Lost seats | 136 | 170 |
| Mean final cities | 168.08 | 151.94 |
| Mean cities at rounds 100 / 200 | 65.8 / 90.0 | 55.2 / 77.1 |
| Field armies destroyed per 100 campaign rounds | 2.84 | 2.20 |
| Standing heavy infantry / archer / light infantry battalions trained | 45,681 / 40,407 / 365 | 48,435 / 24,068 / 0 |
| Light infantry mercenary battalions hired | 33,748 | 24,754 |
| Mean standing training spend | 68,661 | 69,767 |
| Heavy infantry / archer share of sampled army slots | 49.5% / 32.7% | 63.7% / 22.9% |

The candidate won 43 pairs that current recruitment did not and gave up 15 wins. Both won 20 and neither won 362. The paired mean city difference was **−16.14 ± 4.48** (one standard error), with the candidate ahead in 165 pairs, behind in 234 and tied in 41. The candidate alone lost its seat in 78 pairs, compared with 44 for current recruitment alone.

Field army losses include armies destroyed attacking or defending, divided by total played campaign rounds in each arm. The 23% lower rate is a campaign observation. It combines changes in who fought, which battles were taken, and how long seats survived. Round 100 and 200 means carry forward final city counts for early endings. The candidate's city deficit was already visible at round 100. Total seat losses attributed to conquest rose from 23 to 99, while losses attributed to debt fell from 71 to 44 and unpopularity from 42 to 27. The schedule changed army composition and the timing of recruitment together. These games do not isolate why expansion slowed.

| Nation | Wins, current → candidate | Lost seats, current → candidate | Mean final city difference |
|---|---:|---:|---:|
| Ptolemaic | 18 → 27 | 0 → 2 | +5.80 |
| Seleucid | 11 → 22 | 1 → 1 | +13.45 |
| Carthage | 5 → 13 | 2 → 0 | +25.15 |
| Rome | 0 → 1 | 9 → 10 | +4.93 |
| Greece | 1 → 0 | 3 → 8 | −6.73 |
| Macedonia | 0 → 0 | 12 → 11 | −22.50 |
| Media | 0 → 0 | 12 → 14 | −73.23 |
| Armenia | 0 → 0 | 28 → 38 | −36.75 |
| Bithynia | 0 → 0 | 22 → 30 | −47.08 |
| Thracia | 0 → 0 | 15 → 18 | −33.88 |
| Numidia | 0 → 0 | 32 → 38 | −6.73 |

## Plan before play

Compare the established remake standing recruitment schedule against a repeating heavy infantry, heavy infantry, archer schedule. The candidate waits when the next scheduled battalion is unaffordable. The standard troop counts, costs, budget checks and mobilization rules apply. Mercenary selection and hiring rules, including light infantry eligibility, are identical across arms. Both use local treasury payments and the same Guard and recovery configuration as the local arm of issue #4.

Play 40 fresh paired seeds for each of Ptolemaic, Seleucid, Carthage, Rome, Greece, Macedonia, Media, Armenia, Bithynia, Thracia and Numidia. The plan has 440 pairs and 880 campaigns. Its SHA-256 is `e499a6aa8b9b834bba75acd18908870b30c0ed7a1aa2f19457db59a64f252ab4`. The trials use player information, the human seat, Focus v3, formula battles between other nations and repeated interrupted turns. Replay every win.

Predict fewer field armies destroyed per 100 campaign rounds across attacks and defences combined. Check siege pace, because adding heavy infantry can displace useful archers. Report wins, near wins, total seats lost, mean final cities and nation-level shifts. Record accepted standing orders, training spending, light mercenary hires and sampled troop and slot shares. Use [the lab rule](../../RULES.md) for the adoption check and keep the OpenIC2 development results separate.
