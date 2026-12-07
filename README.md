# cain-42-frontier-research-lines

**CAIN-42 is an AGI–RSI superorganism on a Byzantine trust fabric. It doesn't read prompts; it gates actions.**
Main repo: [CAIN-42-Superorganism](https://github.com/cainstudio/CAIN-42-Superorganism) · **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL**

Frontier research lines: transfer, real benchmarks (CLADDER, ARC), Level-E, lineage exchange, open-world foundries.

**110 OMEGA-sealed evidence bundles.** Each is preregistered and signed (Ed25519 manifest, per-file SHA-256, Merkle root) and ships a standalone offline verifier that imports no CAIN code (two exceptions, `ice2` and `ice3`, import the withheld engine and are listed as known failures). Positive, partial and negative results are published alike.


Engine source is withheld (FIRME AI CORPORATION IP). Verification is record-level. Seals: [cain-42-verifier-kits](https://github.com/cainstudio/cain-42-verifier-kits).


## Audit it yourself

```bash
git clone --depth 1 https://github.com/cainstudio/cain-42-frontier-research-lines && cd cain-42-frontier-research-lines
python3 -m venv v && v/bin/pip install -r requirements-audit.txt
v/bin/python verify_all.py --full        # run every bundle's verifier (can take several minutes)
v/bin/python verify_all.py               # quick: integrity checks; a skipped verifier shows as PARTIAL, not PASS
```

For each bundle, `verify_all.py` checks the OMEGA seal's Ed25519 signature, recomputes the Merkle root inside that seal, hashes every file, compares all names and bytes with a signed content ledger, and runs the bundle's own verifier on a clean copy. Exit code 0 means every bundle passed; 1 means a check failed; 2 means something was not checked.

**Our own full run: 103 of 110 PASS, 2 FAIL, 3 PARTIAL, 2 UNSUPPORTED, 0 BLOCKED** (`REFERENCE_RESULTS.json`).

| Not a PASS | State | Why |
|---|---|---|
| `arcx-color-role-2026-12-01` | PARTIAL | weak_root_covers_first_file_only |
| `arcx2-object-centric-2026-12-02` | PARTIAL | weak_root_covers_first_file_only |
| `frj-research-judgment-2026-11-29` | FAIL | two files were added after sealing; its verifier requires the exact sealed file set |
| `gtx-governed-transfer-2026-11-29` | FAIL | GTX_VERIFICATION_RESULTS.json was regenerated after sealing |
| `ice2-heterogeneous-portfolio-2026-11-29` | UNSUPPORTED | verifier_imports_withheld_code:cain |
| `ice3-three-paradigm-2026-11-29` | UNSUPPORTED | verifier_imports_withheld_code:cain |
| `rca-rsi-failure-2026-12-01` | PARTIAL | weak_root_covers_first_file_only |

PASS means the published records are intact and internally consistent. It does not re-run the experiments and is not a third-party review: the seals, ledger, verifiers and this script all come from CAIN-42.

**Correction, 2026-12-07:** kit 1 counted skipped verifiers as passes, did not check seal signatures and did not fail on a root mismatch. Kit 2 fixes this. The earlier results are superseded.

| Bundle | OMEGA seal | Sealed |
|---|---|---|
| [`arcx2-object-centric-2026-12-02`](bundles/arcx2-object-centric-2026-12-02/) | OMEGA-000001659 | 2026-12-02 |
| [`rsi-depth-2c-hybrid-smooth-nonsmooth-2026-12-01`](bundles/rsi-depth-2c-hybrid-smooth-nonsmooth-2026-12-01/) | OMEGA-000001578 | 2026-12-01 |
| [`clt-2b-residual-gate-transfer-2026-12-01`](bundles/clt-2b-residual-gate-transfer-2026-12-01/) | OMEGA-000001577 | 2026-12-01 |
| [`lex3-fidelity-falsification-2026-12-01`](bundles/lex3-fidelity-falsification-2026-12-01/) | OMEGA-000001574 | 2026-12-01 |
| [`rca1-root-cause-2026-12-01`](bundles/rca1-root-cause-2026-12-01/) | OMEGA-000001572 | 2026-12-01 |
| [`lve12-frontier-acquisition-2026-12-01`](bundles/lve12-frontier-acquisition-2026-12-01/) | OMEGA-000001571 | 2026-12-01 |
| [`repro-kits-omega-inf2-2026-12-01`](bundles/repro-kits-omega-inf2-2026-12-01/) | OMEGA-000001570 | 2026-12-01 |
| [`model-rsi-1b-real-llm-discovery-2026-12-01`](bundles/model-rsi-1b-real-llm-discovery-2026-12-01/) | OMEGA-000001568 | 2026-12-01 |
| [`model-rsi-1-real-llm-discovery-2026-12-01`](bundles/model-rsi-1-real-llm-discovery-2026-12-01/) | OMEGA-000001567 | 2026-12-01 |
| [`rwt-1-real-world-transfer-2026-12-01`](bundles/rwt-1-real-world-transfer-2026-12-01/) | OMEGA-000001566 | 2026-12-01 |
| [`k3-2-identifiability-breakthrough-2026-12-01`](bundles/k3-2-identifiability-breakthrough-2026-12-01/) | OMEGA-000001562 | 2026-12-01 |
| [`sml-2-superorganism-loop-efficiency-2026-12-01`](bundles/sml-2-superorganism-loop-efficiency-2026-12-01/) | OMEGA-000001561 | 2026-12-01 |
| [`rca-rsi-failure-2026-12-01`](bundles/rca-rsi-failure-2026-12-01/) | OMEGA-000001560 | 2026-12-01 |
| [`clt-2-open-world-cross-lineage-2026-12-01`](bundles/clt-2-open-world-cross-lineage-2026-12-01/) | OMEGA-000001559 | 2026-12-01 |
| [`ror3-protocol-ablation-2026-12-01`](bundles/ror3-protocol-ablation-2026-12-01/) | OMEGA-000001558 | 2026-12-01 |
| [`mal-2-auto-mechanism-discovery-2026-12-01`](bundles/mal-2-auto-mechanism-discovery-2026-12-01/) | OMEGA-000001556 | 2026-12-01 |
| [`rsi-rungs-2b-validated-rungs-2026-12-01`](bundles/rsi-rungs-2b-validated-rungs-2026-12-01/) | OMEGA-000001555 | 2026-12-01 |
| [`lve11-operator-supply-2026-12-01`](bundles/lve11-operator-supply-2026-12-01/) | OMEGA-000001552 | 2026-12-01 |
| [`ler3-level-e-docket-2026-12-01`](bundles/ler3-level-e-docket-2026-12-01/) | OMEGA-000001548 | 2026-12-01 |
| [`arcx-color-role-2026-12-01`](bundles/arcx-color-role-2026-12-01/) | OMEGA-000001546 | 2026-12-01 |
| [`lve10-gate-calibration-2026-12-01`](bundles/lve10-gate-calibration-2026-12-01/) | OMEGA-000001545 | 2026-12-01 |
| [`ror2-third-visit-2026-12-01`](bundles/ror2-third-visit-2026-12-01/) | OMEGA-000001543 | 2026-12-01 |
| [`ler2-cost-of-discovery-2026-12-01`](bundles/ler2-cost-of-discovery-2026-12-01/) | OMEGA-000001539 | 2026-12-01 |
| [`lve9-compounding-process-2026-12-01`](bundles/lve9-compounding-process-2026-12-01/) | OMEGA-000001537 | 2026-12-01 |
| [`ror1-research-organism-2026-12-01`](bundles/ror1-research-organism-2026-12-01/) | OMEGA-000001536 | 2026-12-01 |
| [`ler1-level-e-replication-2026-12-01`](bundles/ler1-level-e-replication-2026-12-01/) | OMEGA-000001534 | 2026-12-01 |
| [`lex1-recursive-process-2026-12-01`](bundles/lex1-recursive-process-2026-12-01/) | OMEGA-000001533 | 2026-12-01 |
| [`rde-1-recursive-discovery-2026-12-01`](bundles/rde-1-recursive-discovery-2026-12-01/) | OMEGA-000001529 | 2026-12-01 |
| [`vista-1-search-prior-2026-12-01`](bundles/vista-1-search-prior-2026-12-01/) | OMEGA-000001526 | 2026-12-01 |
| [`lve8-grammar-level-e-2026-12-01`](bundles/lve8-grammar-level-e-2026-12-01/) | OMEGA-000001511 | 2026-12-01 |
| [`lve7-nonfixed-level-e-2026-12-01`](bundles/lve7-nonfixed-level-e-2026-12-01/) | OMEGA-000001507 | 2026-12-01 |
| [`rsi-evidence-audit-2026-12-01`](bundles/rsi-evidence-audit-2026-12-01/) | OMEGA-000001495 | 2026-12-01 |
| [`rsi-rl2d-powered-2026-12-01`](bundles/rsi-rl2d-powered-2026-12-01/) | OMEGA-000001493 | 2026-12-01 |
| [`rl2d-powered-rep2-2026-12-01`](bundles/rl2d-powered-rep2-2026-12-01/) | OMEGA-000001483 | 2026-12-01 |
| [`rl2d-powered-replication-2026-12-01`](bundles/rl2d-powered-replication-2026-12-01/) | OMEGA-000001377 | 2026-12-01 |
| [`lrl-lineage-relay-2026-12-01`](bundles/lrl-lineage-relay-2026-12-01/) | OMEGA-000001365 | 2026-12-01 |
| [`gfs-algebraic-improver-2026-12-01`](bundles/gfs-algebraic-improver-2026-12-01/) | OMEGA-000001350 | 2026-12-01 |
| [`rsi-k3-oracle-budget-2026-12-01`](bundles/rsi-k3-oracle-budget-2026-12-01/) | OMEGA-000001349 | 2026-12-01 |
| [`rsi-gen-phase2-2026-12-01`](bundles/rsi-gen-phase2-2026-12-01/) | OMEGA-000001348 | 2026-12-01 |
| [`mal-mechanism-library-2026-12-01`](bundles/mal-mechanism-library-2026-12-01/) | OMEGA-000001345 | 2026-12-01 |
| [`rsi-k3-exhaustive-2026-12-01`](bundles/rsi-k3-exhaustive-2026-12-01/) | OMEGA-000001343 | 2026-12-01 |
| [`clt-cross-lineage-transfer-2026-11-30`](bundles/clt-cross-lineage-transfer-2026-11-30/) | OMEGA-000001342 | 2026-12-01 |
| [`rsi-depth-k3-2026-12-01`](bundles/rsi-depth-k3-2026-12-01/) | OMEGA-000001341 | 2026-12-01 |
| [`sml-superorganism-loop-2026-11-30`](bundles/sml-superorganism-loop-2026-11-30/) | OMEGA-000001339 | 2026-12-01 |
| [`rdl-depth-ladder-2026-12-01`](bundles/rdl-depth-ladder-2026-12-01/) | OMEGA-000001338 | 2026-12-01 |
| [`rsi-r6-label-budget-2026-12-01`](bundles/rsi-r6-label-budget-2026-12-01/) | OMEGA-000001337 | 2026-12-01 |
| [`rsi-depth-100-2026-12-01`](bundles/rsi-depth-100-2026-12-01/) | OMEGA-000001336 | 2026-12-01 |
| [`mgt-materiality-gate-2026-12-01`](bundles/mgt-materiality-gate-2026-12-01/) | OMEGA-000001333 | 2026-12-01 |
| [`rsi-r6-evidence-2026-12-01`](bundles/rsi-r6-evidence-2026-12-01/) | OMEGA-000001326 | 2026-12-01 |
| [`xir-clean-room-replication-2026-11-30`](bundles/xir-clean-room-replication-2026-11-30/) | OMEGA-000001325 | 2026-12-01 |
| [`rsi-rung6-mechanistic-2026-12-01`](bundles/rsi-rung6-mechanistic-2026-12-01/) | OMEGA-000001324 | 2026-12-01 |
| [`rsi-twelfth-independent-2026-12-01`](bundles/rsi-twelfth-independent-2026-12-01/) | OMEGA-000001323 | 2026-12-01 |
| [`rsi-twelfth-rung-2026-11-30`](bundles/rsi-twelfth-rung-2026-11-30/) | OMEGA-000001322 | 2026-12-01 |
| [`rse-representation-expansion-2026-11-30`](bundles/rse-representation-expansion-2026-11-30/) | OMEGA-000001321 | 2026-11-30 |
| [`rsi-ninth-rung-2026-11-30`](bundles/rsi-ninth-rung-2026-11-30/) | OMEGA-000001320 | 2026-11-30 |
| [`rsi-rungs-sixth-2026-11-30`](bundles/rsi-rungs-sixth-2026-11-30/) | OMEGA-000001318 | 2026-11-30 |
| [`rsi-alphabet-expansion-2026-11-30`](bundles/rsi-alphabet-expansion-2026-11-30/) | OMEGA-000001315 | 2026-11-30 |
| [`rsi-ascent-fifth-rung-2026-11-30`](bundles/rsi-ascent-fifth-rung-2026-11-30/) | OMEGA-000001313 | 2026-11-30 |
| [`rbl-repeated-block-2026-11-30`](bundles/rbl-repeated-block-2026-11-30/) | OMEGA-000001257 | 2026-11-30 |
| [`pwr-block-budget-2026-11-30`](bundles/pwr-block-budget-2026-11-30/) | OMEGA-000001069 | 2026-11-30 |
| [`hpx-operator-headroom-2026-11-30`](bundles/hpx-operator-headroom-2026-11-30/) | OMEGA-000001036 | 2026-11-30 |
| [`rtr-waste-router-2026-11-30`](bundles/rtr-waste-router-2026-11-30/) | OMEGA-000001033 | 2026-11-30 |
| [`rsib-powered-meta-2026-11-30`](bundles/rsib-powered-meta-2026-11-30/) | OMEGA-000001008 | 2026-11-30 |
| [`review-packet-cladder-lev2-2026-11-30`](bundles/review-packet-cladder-lev2-2026-11-30/) | OMEGA-000001005 | 2026-11-30 |
| [`cladder-full-1-2026-11-30`](bundles/cladder-full-1-2026-11-30/) | OMEGA-000001000 | 2026-11-30 |
| [`p16-real-traffic-ap-2026-11-30`](bundles/p16-real-traffic-ap-2026-11-30/) | OMEGA-000000986 | 2026-11-30 |
| [`p17-real-traffic-graded-2026-11-30`](bundles/p17-real-traffic-graded-2026-11-30/) | OMEGA-000000985 | 2026-11-30 |
| [`eg-docket-2026-11-30`](bundles/eg-docket-2026-11-30/) | OMEGA-000000983 | 2026-11-30 |
| [`mod1-model-primitive-invention-2026-11-29`](bundles/mod1-model-primitive-invention-2026-11-29/) | OMEGA-000000982 | 2026-11-30 |
| [`mod1c-heldout-family-hint-2026-11-29`](bundles/mod1c-heldout-family-hint-2026-11-29/) | OMEGA-000000981 | 2026-11-29 |
| [`mod1b-heldout-family-2026-11-29`](bundles/mod1b-heldout-family-2026-11-29/) | OMEGA-000000979 | 2026-11-29 |
| [`evidence-genesis-corpus-2026-11-29`](bundles/evidence-genesis-corpus-2026-11-29/) | OMEGA-000000975 | 2026-11-29 |
| [`mth2-corrected-equal-budget-2026-11-29`](bundles/mth2-corrected-equal-budget-2026-11-29/) | OMEGA-000000963 | 2026-11-29 |
| [`p7-substrate-powered-2026-11-29`](bundles/p7-substrate-powered-2026-11-29/) | OMEGA-000000962 | 2026-11-29 |
| [`p6-substrate-transfer-2026-11-29`](bundles/p6-substrate-transfer-2026-11-29/) | OMEGA-000000960 | 2026-11-29 |
| [`mth1-methodology-selection-2026-11-29`](bundles/mth1-methodology-selection-2026-11-29/) | OMEGA-000000959 | 2026-11-29 |
| [`lex2-induced-divergence-2026-11-29`](bundles/lex2-induced-divergence-2026-11-29/) | OMEGA-000000958 | 2026-11-29 |
| [`p5-paired-meta-selection-2026-11-29`](bundles/p5-paired-meta-selection-2026-11-29/) | OMEGA-000000957 | 2026-11-29 |
| [`iocp3-governed-campaign-2026-11-29`](bundles/iocp3-governed-campaign-2026-11-29/) | OMEGA-000000956 | 2026-11-29 |
| [`p4-paired-selection-2026-11-29`](bundles/p4-paired-selection-2026-11-29/) | OMEGA-000000955 | 2026-11-29 |
| [`p3-transfer-matrix-2026-11-29`](bundles/p3-transfer-matrix-2026-11-29/) | OMEGA-000000953 | 2026-11-29 |
| [`lex-lineage-exchange-2026-11-29`](bundles/lex-lineage-exchange-2026-11-29/) | OMEGA-000000952 | 2026-11-29 |
| [`iocp2-benchmark-reproduction-2026-11-29`](bundles/iocp2-benchmark-reproduction-2026-11-29/) | OMEGA-000000950 | 2026-11-29 |
| [`iocp-intelligence-operations-2026-11-29`](bundles/iocp-intelligence-operations-2026-11-29/) | OMEGA-000000944 | 2026-11-29 |
| [`genesis2-pure-rsi-2026-11-29`](bundles/genesis2-pure-rsi-2026-11-29/) | OMEGA-000000943 | 2026-11-29 |
| [`samp1-sample-frontier-2026-11-29`](bundles/samp1-sample-frontier-2026-11-29/) | OMEGA-000000920 | 2026-11-29 |
| [`pds-portfolio-ceiling-2026-11-29`](bundles/pds-portfolio-ceiling-2026-11-29/) | OMEGA-000000918 | 2026-11-29 |
| [`ice3-three-paradigm-2026-11-29`](bundles/ice3-three-paradigm-2026-11-29/) | OMEGA-000000913 | 2026-11-29 |
| [`pad-pareto-admission-2026-11-29`](bundles/pad-pareto-admission-2026-11-29/) | OMEGA-000000909 | 2026-11-29 |
| [`ice2-heterogeneous-portfolio-2026-11-29`](bundles/ice2-heterogeneous-portfolio-2026-11-29/) | OMEGA-000000906 | 2026-11-29 |
| [`mec1-mechanism-class-2026-11-29`](bundles/mec1-mechanism-class-2026-11-29/) | OMEGA-000000905 | 2026-11-29 |
| [`fdy-open-world-foundry-2026-11-29`](bundles/fdy-open-world-foundry-2026-11-29/) | OMEGA-000000900 | 2026-11-29 |
| [`ice-intelligence-compounding-2026-11-29`](bundles/ice-intelligence-compounding-2026-11-29/) | OMEGA-000000898 | 2026-11-29 |
| [`oec2-top-k-composition-2026-11-29`](bundles/oec2-top-k-composition-2026-11-29/) | OMEGA-000000899 | 2026-11-29 |
| [`oec-open-ended-composition-2026-11-29`](bundles/oec-open-ended-composition-2026-11-29/) | OMEGA-000000897 | 2026-11-29 |
| [`soo-self-originating-2026-11-29`](bundles/soo-self-originating-2026-11-29/) | OMEGA-000000896 | 2026-11-29 |
| [`mfo-frontier-organism-2026-11-29`](bundles/mfo-frontier-organism-2026-11-29/) | OMEGA-000000885 | 2026-11-29 |
| [`frj-research-judgment-2026-11-29`](bundles/frj-research-judgment-2026-11-29/) | OMEGA-000000873 | 2026-11-29 |
| [`gtx-governed-transfer-2026-11-29`](bundles/gtx-governed-transfer-2026-11-29/) | OMEGA-000000872 | 2026-11-29 |
| [`scope-signed-call-2026-11-29`](bundles/scope-signed-call-2026-11-29/) | OMEGA-000000864 | 2026-11-28 |
| [`lse-registry-lease-2026-11-28`](bundles/lse-registry-lease-2026-11-28/) | OMEGA-000000852 | 2026-11-28 |
| [`gmz-assurance-succession-2026-11-29`](bundles/gmz-assurance-succession-2026-11-29/) | OMEGA-000000851 | 2026-11-28 |
| [`rvp-reviewer-packet-2026-11-29`](bundles/rvp-reviewer-packet-2026-11-29/) | OMEGA-000000846 | 2026-11-28 |
| [`oid-organism-integrity-2026-11-28`](bundles/oid-organism-integrity-2026-11-28/) | OMEGA-000000769 | 2026-11-28 |
| [`quorum-memory-rsi-2026-11-27`](bundles/quorum-memory-rsi-2026-11-27/) | OMEGA-000000581 | 2026-11-27 |
| [`shared-memory-rsi-borrow-2026-11-27`](bundles/shared-memory-rsi-borrow-2026-11-27/) | OMEGA-000000568 | 2026-11-27 |
| [`shared-memory-rsi-2026-11-27`](bundles/shared-memory-rsi-2026-11-27/) | OMEGA-000000557 | 2026-11-27 |
| [`pbft-safety-hardening-2026-11-26`](bundles/pbft-safety-hardening-2026-11-26/) | OMEGA-000000363 | 2026-11-26 |
| [`pbft-safety-fix-2026-11-24`](bundles/pbft-safety-fix-2026-11-24/) | OMEGA-000000157 | 2026-11-24 |
| [`e95-recursive-intelligence-2026-11-18`](bundles/e95-recursive-intelligence-2026-11-18/) | OMEGA-000000070 | 2026-11-23 |
