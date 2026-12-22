# Companion 4D strong end — December 22, 2026

Companion 4D SU(2) research, registered in the 4D atlas on December 22 (now 168 proof nodes). The strong end now reaches Wilson mixing for **β ≤ 17/50 = 0.34**, up from β ≤ 23/125 on December 21, together with a lattice transfer bound at fixed spacing. These are 4D Wilson-lattice records. They are not finite S₃ measurements, they do not change any finite record here, and they are not a continuum statement.

| 4D atlas node | Result | Status |
|---|---|---|
| YM4-STRONG-R0, R1 (Dec 21) | Wilson mixing for β < 1/9, then β ≤ 23/125 after one exact decimation | DRAFT_CHECKED |
| YM4-STRONG-R2 | second exact decimation: β ≤ 13/40 | DRAFT_CHECKED |
| YM4-STRONG-R69 | individual density costs and a conditional-variance lift: β ≤ 163/500 | DRAFT_CHECKED |
| YM4-STRONG-R3 | direct third elimination: β ≤ 1/3 | DRAFT_CHECKED |
| YM4-STRONG-R72 | revised comparison: β ≤ 17/50; full heat-bath gap > 1/1648 there and > 1/32 at 13/40 | DRAFT_CHECKED |
| YM4-TRANSFER-R72 | signed-time comparison: lattice transfer bound m_lat ≥ log z, above 2/21 per time step at β = 17/50 and above 2/3 at 13/40; uniform in spatial volume, fixed lattice spacing | DRAFT_CHECKED |

**Evidence.** Nine integer-only checkers, byte-identical to the metatagging repository at `5a23dc5` (its PRs #20–#23, targets frozen before each import, post-exploration), are replayed in the 4D repository's CI by `tests/test_ym4_strong_end_chain.py`, with independent lattice reconstructions and failing controls. [4D PR #295](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/295) merged at `bfded556babd3376b8c22184a383e6594cb977eb` after 29 workflows passed.

**Corrected edition.** The first edition of the Review 72 note had one slip on page 6 (125t²/384 for 150t²/384). The outside AI reissued it the same day; its page 6 checker and the corrected range checker were added with expected outputs frozen first, and three computations agree that the variance budget stays below 0.0052 (0.0051240 at 17/50). Only four variance ceilings change; the matrices, gaps and transfer floors do not. [4D PR #296](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/pull/296) merged at `148de257c01367fb1d13eebaffc665f629ca832f`; [corrected PDF](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/148de257c01367fb1d13eebaffc665f629ca832f/docs/certificate-atlas/YM4-COMPARISON72-CORRECTED-20261222.pdf).

**Review.** The analysis is a written proof, audited by AI. The repository owner read the rank-2 analysis and the Review 72 note and agrees. No external review.

**Scope.** Strong coupling at fixed lattice spacing. 17/50 is 7.4 times below β = 5/2, where the measured SU(2) gap sits. YM4-27S, YM4-27, YM4-Q07, YM4-Q08 and the continuum mass gap YM4-Q10 remain OPEN. The original finite 3×4 S₃ Wilson acceptance (PR #350) is unchanged.

[Source-pinned 4D note](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/bfded556babd3376b8c22184a383e6594cb977eb/docs/certificate-atlas/NOTE-YM4-STRONG-END-CHAIN-20261222.md) · [4D bridge ledger](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/bfded556babd3376b8c22184a383e6594cb977eb/docs/certificate-atlas/BRIDGE-LEDGER.md) · [4D atlas](https://github.com/JesseBrown1980/yang-mills-4-dimensional-continum-proof/blob/bfded556babd3376b8c22184a383e6594cb977eb/docs/certificate-atlas/README.md) · [machine-readable record](COMPANION-STRONG-END-20261222.json).
