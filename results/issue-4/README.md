# Issue #4 · Guard versus local over 240 pairs

## Repaired comparison

[Actions run 52169319412](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52169319412) started automatically on the [merge of #5](https://github.com/diegoami/open_imperial_conquest_lab/commit/9fa005ffee022f9cac1d9003c153b80e3a01e2e8). The [new fixed plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/9fa005ffee022f9cac1d9003c153b80e3a01e2e8/experiments/issue-4.json) compares local payments with and without guard on 40 fresh seeds for each of six nations. Four workers share 480 campaigns. Check all 240 pairs and victory replays before drawing a conclusion.

For automated follow-up, query the plan's merge SHA with the explicit `push` event. Check `workflow_dispatch` separately. The collector publishes this single-phase trial to `runs/issue-4/52169319412-<attempt>/fixed/` on the results branch after success.

## Original attempt

The registered Actions run finished with a failure. Nine campaign shards succeeded and seven failed. Each failed job named a `guard` campaign, and Actions skipped collection and publication. The incomplete grid cannot support a campaign verdict. [Issue #4](https://github.com/diegoami/open_imperial_conquest_lab/issues/4) · [Paired campaigns run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740)

## Registered comparison

The fixed plan calls for 480 campaigns across 240 paired seeds, with 40 pairs each for Media, Seleucid, Ptolemaic, Carthage, Rome and Macedonia. Both arms use town-only treasury transfers. Guard also checks projected post-siege exposure and can interrupt recruiting and ferry assignments. The lab revision is `86cfae5abb7aa0ac29937d880f7818d99db134c7` and the remake revision is `5d153a74391c5d6099d90db4b591c0542db7ad42`. [Frozen plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/86cfae5abb7aa0ac29937d880f7818d99db134c7/experiments/guard-large.json)

## Failure and repair

Shard 3 produced 9 of its 30 assigned campaign records. Seleucid seed `451781342` failed in the `guard` arm. The recruiter's chosen exit left the range of every hostile near its starting tile and entered the range of another visible hostile. The adapter took the minimum forecast retention over the starting threats still near the exit. That set was empty, so `Strategist.Interrupt` threw `InvalidOperationException`. [Failed job](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/job/161225565173) · [Partial shard artifact](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52139681740/artifacts/17987219336)

The repair scores retention against visible hostiles near the exit. Four `guard` seeds from failed Actions shards reproduced the same exception locally. On each seed the repaired build matched the trace before the fault and completed the campaign at the time limit. All 21 lab tests and the pull request verification job passed. [Lab adapter fix](https://github.com/diegoami/open_imperial_conquest_lab/pull/5) · [Verification job](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52142181320/job/161233466363)

| Nation | Seed | Matching trace entries before the original crash |
|---|---:|---:|
| Seleucid | 451781342 | 39 |
| Seleucid | 602786588 | 129 |
| Rome | 1785173232 | 1,210 |
| Rome | 794863961 | 176 |

## Recommendation

Keep `guard` out of live play pending a complete comparison. The repair can change guard decisions, so the proposed plan reserves 240 fresh paired seeds with no overlap with prior remake plans. The repaired comparison is linked above. Require the complete grid and replay every victory. [Proposed plan](https://github.com/diegoami/open_imperial_conquest_lab/blob/0f3b947dcbf9d68f789fdffa002415f828c19b45/experiments/issue-4.json) · [Decision rule](../../RULES.md)
