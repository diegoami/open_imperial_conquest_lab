# Issue #4 · Guard versus local over 240 pairs

## Repaired comparison

Guard passed the aggregate non-regression check. All 480 campaigns completed on 240 fresh paired seeds, with 40 pairs for each of six nations. Actions replayed all 87 wins over 285,807 verified steps. The published grid matches the frozen plan, the lab merge commit `9fa005ffee022f9cac1d9003c153b80e3a01e2e8`, and the remake commit `5d153a74391c5d6099d90db4b591c0542db7ad42`. The downloaded artifact matches the copy on the `results` branch. [Frozen plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/9fa005ffee022f9cac1d9003c153b80e3a01e2e8/experiments/issue-4.json) · [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52169319412) · [Published tables and campaign records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-4/52169319412-1/fixed)

The merge of PR #5 triggered this four-worker run automatically. For automated follow-up, query the plan’s merge SHA with the explicit `push` event. Check `workflow_dispatch` separately. The successful single-phase collector published the records under `runs/issue-4/52169319412-1/fixed/` on the `results` branch.

| Measure | Local | Guard |
|---|---:|---:|
| Wins | 41 | 46 |
| Near wins | 52 | 42 |
| Lost seats | 38 | 23 |
| Mean final cities | 238.44 | 242.03 |
| Armies destroyed while defending | 2,456 | 2,008 |
| Armies destroyed while attacking | 431 | 483 |

Guard won 28 pairs that local did not win and gave up 23 local wins. Both won 18 pairs. There were 24 seats lost only by local and nine lost only by guard. Guard's mean paired gain was 3.59 cities with a standard error of 4.78. Final city totals improved in 106 pairs, fell in 108 and tied in 26. [Paired decision](https://github.com/diegoami/open_imperial_conquest_lab/blob/results/runs/issue-4/52169319412-1/fixed/decision.json)

| Nation | Change in wins | Change in seats lost | Change in mean cities | Change in armies caught |
|---|---:|---:|---:|---:|
| Media | −1 | −2 | −8.15 | −6 |
| Seleucid | +4 | −1 | +9.75 | −77 |
| Ptolemaic | +2 | −1 | −0.23 | −1 |
| Carthage | +1 | −1 | +10.78 | −154 |
| Rome | −1 | −5 | −9.68 | −111 |
| Macedonia | 0 | −5 | +19.08 | −99 |

Changes are guard minus local. Media and Rome each lost their one control win and averaged fewer cities, while fewer seats were eliminated. Both city estimates have standard errors above 13 cities at 40 pairs. [Per-nation results](https://github.com/diegoami/open_imperial_conquest_lab/blob/results/runs/issue-4/52169319412-1/fixed/README.md)

Guard lost 18.2% fewer armies while defending. The destruction rate fell from 30.25% of 8,120 defences to 25.53% of 7,866. First incoming attacks with a prior survival forecast under 55% fell from 1,654 to 1,182. Guard logged 3,347 recruiter and ferry escapes, 116 merges and 8,984 siege vetoes. These are counts of recorded decisions. Attacking army losses rose 12.1%, field casualties rose 2.8%, and total deserters rose 7.4% across the campaigns. Guard campaigns averaged 441 rounds against 431 for local. [Defences and campaign metrics](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/issue-4/52169319412-1/fixed)

**Recommendation.** Keep the defensive guard behavior as a lab improvement. It reduced dangerous defensive engagements and passed the aggregate campaign check. Evidence for stronger overall play is inconclusive. Before proposing the full package for live play, examine the Media and Rome pairs and isolate the recruiter and ferry interventions from siege projection. Use attacking losses and conquest pace alongside defensive survival when evaluating any follow-up. [Decision rule](../../RULES.md)

## Original run

The registered Actions run finished with a failure. Nine campaign shards succeeded and seven failed. Each failed job named a `guard` campaign, and Actions skipped collection and publication. The incomplete grid cannot support a campaign verdict. [Issue #4](https://github.com/diegoami/open_imperial_conquest_lab/issues/4) · [Paired campaigns run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740)

### Registered comparison

The fixed plan calls for 480 campaigns across 240 paired seeds, with 40 pairs each for Media, Seleucid, Ptolemaic, Carthage, Rome and Macedonia. Both arms use town-only treasury transfers. Guard also checks projected post-siege exposure and can interrupt recruiting and ferry assignments. The lab revision is `86cfae5abb7aa0ac29937d880f7818d99db134c7` and the remake revision is `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Frozen plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/86cfae5abb7aa0ac29937d880f7818d99db134c7/experiments/guard-large.json)

### Failure and repair

Shard 3 produced 9 of its 30 assigned campaign records. Seleucid seed `451781342` failed in the `guard` arm. The recruiter's chosen exit left the range of every hostile near its starting tile and entered the range of another visible hostile. The adapter took the minimum forecast retention over the starting threats still near the exit. That set was empty, so `Strategist.Interrupt` threw `InvalidOperationException`. [Failed job](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/job/161225565173) · [Partial shard artifact](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/artifacts/17987219336)

The repair scores retention against visible hostiles near the exit. Four `guard` seeds from failed Actions shards reproduced the same exception locally. On each seed the repaired build matched the trace before the fault and completed the campaign at the time limit. All 21 lab tests and the pull request verification job passed. [Lab adapter fix](https://github.com/diegoami/open_imperial_conquest_lab/pull/5) · [Verification job](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52142181320/job/161233466363)

| Nation | Seed | Matching trace entries before the original crash |
|---|---:|---:|
| Seleucid | 451781342 | 39 |
| Seleucid | 602786588 | 129 |
| Rome | 1785173232 | 1,210 |
| Rome | 794863961 | 176 |

Review before merging PR #5 reproduced the same exception on the remaining three failing seeds from the Actions logs. The repaired build matched the trace before each fault and reached the campaign deadline. All seven seeds were diagnostic cases and were excluded from the repaired comparison. [Merged repair](https://github.com/diegoami/open_imperial_conquest_lab/pull/5)
