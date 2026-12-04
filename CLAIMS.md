# Claims, and how each could be verified or refuted

This file separates what the repo can prove today from what it cannot. Bundle reports and
`LIMITATIONS.md` files are the primary sources; nothing here is stronger than they are.

## What `verify_all.py` establishes

Record integrity only: every file matches its manifest, Merkle roots match the OMEGA seal files in
this repo, and the offline verifiers re-derive the published numbers from the published rows.
It does **not** show that an experiment was run as described, or that any conclusion is right.

## Claim registry

| ID | Claim | Status | Evidence in repo | What would verify it | What would refute it |
|---|---|---|---|---|---|
| C1 | AGI has been established | **Not claimed.** README: `AGI: NOT ESTABLISHED` | none | A pre-registered, independently run general-capability evaluation beyond the declared-DSL benchmarks here | n/a |
| C2 | Recursive self-improvement (RSI) occurs | **Experimental, unverified.** README: `RSI: EXPERIMENTAL` | `rsi-*`, `model-rsi-*` bundles (mixed: many `SUPPORTED`, several `NOT_SUPPORTED`, depth studies show saturation, e.g. `rsi-depth-100`: `DEPTH_SATURATION_MEASURED`) | Third-party re-execution of the engine, with the self-modifying step acting on the system's own code or weights (the model-rsi bundles state it does not) | Independent re-run failing to reproduce the gains, or gains matched by a compute-matched flat control |
| C3 | Results transfer across tasks/lineages | **Mixed** (`CROSS_LINEAGE_TRANSFER_PARTIAL`, `TRANSFER_MATRIX_NOT_POSITIVE`, `SELECTION_DOES_NOT_TRANSFER`) | `clt-*`, `rwt-1`, `lex*`, `lrl` | Replication on held-out task families | Same, reversed |
| C4 | Real benchmarks (ARC, CLADDER) | **Negative or bounded** (`arcx`, `arcx2`: `NOT_SUPPORTED`; declared depth-2 DSL, "not a leaderboard claim") | `arcx*`, CLADDER bundles | Official leaderboard submission scored by the benchmark owner | n/a |
| C5 | Records are tamper-evident | **Supported at record level** (106/110 pass; 4 disclosed failures) | `verify_all.py --full` | Independent validation of seal signatures against `cain-42-verifier-kits`; external timestamp of `anchor_roots.py` output | Any hash or root mismatch beyond the 4 known |

## Known limits that block full verification

1. **Engine withheld.** Experiments cannot be re-run; only record-level checks are possible.
   `ice2` and `ice3` verifiers import the withheld `cain` package.
2. **Same-team evidence.** Bundle limitation files repeatedly state "no external reviewer" /
   "0 independent reproductions" (45 of 110 `LIMITATIONS.md` files).
3. **Self-issued seals.** Seal timing rests on the OMEGA system run by the authors. `anchor_roots.py` plus a
   third-party timestamp (not yet done) would fix this going forward, though it cannot prove past timing.
4. **Post-seal changes.** `frj` and `gtx` files changed after sealing (disclosed in `verify_all.py`).
5. **Declared, not general, tasks.** Several studies use constructed landscapes or operator-declared DSLs.

## Path to a decisive verdict (needs actions outside this repo)

1. Provide the engine, or a reference implementation, to an independent party (NDA sandbox is acceptable).
2. Pre-register, with an external timestamp, one test per claim above, with thresholds and stop rules.
3. Have the independent party run it blind on held-out data and publish the result whatever it is.
4. Re-run `verify_all.py --full` on their run's bundle.

Until steps 1–3 happen, the honest status of the AGI and RSI claims is: **not verified, not refuted**.
