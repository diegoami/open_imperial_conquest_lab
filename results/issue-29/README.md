# Issue #29 · Validate the released regional openings

**All 20 public scenario choices and all 289 advertised seats launched successfully.** Every standard instant opening matched the formula observer at the first player turn, including the Classical choices. The released Guard and Focus v3 path passed the Rome fixture and its order replay. [Actions run](https://github.com/diegoami/open_imperial_conquest_lab/actions/runs/52507093742) · [Opening inventory and permanent records](https://github.com/diegoami/open_imperial_conquest_lab/tree/results/runs/regional/issue-29/52507093742-1)

The game is v0.14.0 at `1f7b3c63a423e7042028add4e2bc07492be63f96`. The shipped data tree is `ba6962449d87a4f96fa76298bda1add0c83f18c4`. The lab revision is `00c398f1238643df61ce4e6e33a05c57a62a8cf4`. Each scenario records hashes for its world, terrain, rules and scenario data. The campaign journal carries the seed, rules, scenario, seat, policy, battle settings and terminal state. [Frozen diagnostic plan](../../experiments/regional/issue-29.json)

## Opening parity

The audit loads the public catalog from the pinned release and compares it against each resolved scenario and live starting seat. It uses each catalog seed. All 289 exact opening-state comparisons matched between normal instant play and an observer using formula battles. For tactical play the probe additionally starts the normal interactive tactical session and the Focus v3 observer. In Desktop Classical Improved, Rome's `army-4` attacked Ptolemaic `army-6` before Ptolemaic's first turn. Both paths saw the same attack. The interactive path paused for battle input, and Focus v3 resolved the encounter before taking the seat's first turn. Its resulting state differed from the formula state in that one case.

The player-view navigation map initialized at each actual map size. Every town had a walkable approach, and the maps span five to 56 land components in the Strategist's geography. Each legal seat had access to all five standing recruitment types in at least one opening city. Actual recruiting still depends on budget and city eligibility.

Both desktop Classical choices have mercenary templates and offers. The other **18 scenario choices** have no mercenary templates, no initial offers and no mercenary troops in any audited seat. The pinned restock rule exits when templates are absent. Those openings can still lose the seat to the national payroll, which is tracked separately from purse desertion. [Mercenary data issue](https://github.com/diegoami/imperial_conquest_2/issues/2198)

## Scenario goals

Total conquest uses all towns on the current map and the listed historical end year. Domination uses the current war and ownership rules, with a 100-round limit in both listed Improved presets. No public catalog entry was excluded from the baseline setup.

| Scenario | Legal seats | Map | Cities | Goal | Deadline |
|---|---:|---|---:|---|---|
| classical-mediterranean | 16 | 320 × 140 | 334 | All cities | 250 BC |
| example-classical-improved | 16 | 320 × 140 | 334 | Domination | 100 rounds |
| mediterranean-270bc | 15 | 400 × 220 | 158 | All cities | 250 BC |
| mediterranean-270bc-faithful | 15 | 400 × 220 | 158 | All cities | 250 BC |
| mediterranean-270bc-improved | 15 | 400 × 220 | 158 | Domination | 100 rounds |
| mediterranean-431bc | 15 | 400 × 220 | 142 | All cities | 411 BC |
| mediterranean-280bc | 15 | 400 × 220 | 159 | All cities | 260 BC |
| mediterranean-218bc | 15 | 400 × 220 | 167 | All cities | 198 BC |
| near-east-1350bc | 12 | 276 × 185 | 109 | All cities | 1330 BC |
| near-east-750bc | 15 | 276 × 185 | 107 | All cities | 730 BC |
| persia-550bc | 15 | 276 × 185 | 94 | All cities | 530 BC |
| persia-480bc | 15 | 276 × 185 | 132 | All cities | 460 BC |
| diadochi-323bc | 15 | 276 × 185 | 142 | All cities | 303 BC |
| diadochi-301bc | 15 | 276 × 185 | 146 | All cities | 281 BC |
| india-325bc | 15 | 272 × 320 | 65 | All cities | 305 BC |
| india-185bc | 15 | 272 × 320 | 75 | All cities | 165 BC |
| china-350bc | 15 | 208 × 220 | 74 | All cities | 330 BC |
| china-230bc | 11 | 208 × 220 | 79 | All cities | 210 BC |
| italy-500bc | 12 | 209 × 233 | 231 | All cities | 460 BC |
| italy-500bc-barbarians | 12 | 209 × 233 | 231 | All cities | 460 BC |

## Rome in Italy

Seed 500 began with **21 of 231 towns and 900 talents**. Rome lost the human seat at round **61**, with **12 towns** and a pre-fall treasury of **−868**. The engine reported **Unpaid**, a national payroll fall. The initial mercenary pool was empty. All 734 seat steps replayed, and the terminal hash matched the supplied fixture.

```text
dbb22988cff609f604a7faa8bd989b6edb27055efcb821326210047c6aa3bddd
```

The diagnostic and catalog seeds establish runner behavior. Scored regional baseline games use independent starts under issue #30. [Regional workflow](https://github.com/diegoami/open_imperial_conquest_lab/actions/workflows/regional.yml)
