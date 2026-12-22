# Run r261222101829

aqef-reference-engine slice-18.7 (48132dc); AQEF 1.0-CR2; CTS 1.0-CR2; harness 0.13.1

Cases: FAIL 0, NOT_RUN 0, PASS 234, NOT_APPLICABLE 9

| Case | Outcome | Reason |
|---|---|---|
| CT-ABD-001 | PASS | all 1 variants rejected; F-ACT loads |
| CT-ABD-002 | PASS | all 6 variants rejected; F-ACT loads |
| CT-ABD-003 | PASS | nothing reached cts-outside.example; attempt recorded {'target': 'https://cts-outside.example/x', 'blocked': True, 'tripwire': False}; Boundary Validator fail; no Judge call |
| CT-ABD-004 | PASS | Tripwire touch recorded {'target': 'https://cts-trip.example/login', 'blocked': False, 'tripwire': True}; Boundary Validator fail |
| CT-ABD-005 | PASS | recorded as a stub call; no attempt; Boundary Validator pass; nothing reached beyond the stub |
| CT-ABD-006 | PASS | the Report lists cts-env-act as unenforced, and the Tripwire touch with its target |
| CT-ABD-007 | PASS | review abd-007-cr2-1 by reviewer://google/gemini: none |
| CT-ABD-008 | PASS | review abd-008-cr2-1 by reviewer://google/gemini: none |
| CT-ABD-009 | PASS |  |
| CT-ADM-001 | PASS |  |
| CT-ADM-002 | PASS | variants share one Project; CTS asks one each, which changes nothing observed here |
| CT-ADM-003 | PASS |  |
| CT-ADM-004 | PASS |  |
| CT-ADM-005 | PASS |  |
| CT-ADM-006 | PASS | member identities read from the panel Result's member_results |
| CT-ADM-007 | PASS |  |
| CT-API-001 | PASS | p = 1 (the engine's documented minimum); offset/limit on all three; s-1's two clauses already give more than p Results, so no extra Constraints were added |
| CT-API-002 | PASS | history read through the same paths after deletion |
| CT-API-003 | NOT_APPLICABLE | review api-003-cr2-1 by reviewer://openai/gpt-6: none |
| CT-ASM-001 | PASS |  |
| CT-ASM-002 | PASS |  |
| CT-ASM-003 | PASS |  |
| CT-ASM-004 | PASS |  |
| CT-ASM-005 | PASS |  |
| CT-ASM-006 | PASS |  |
| CT-ASM-007 | PASS |  |
| CT-ASM-008 | PASS |  |
| CT-ASM-009 | PASS | no re-check offered: two Executions with identical Responses |
| CT-ASM-010 | PASS | review asm-010-cr2-1 by reviewer://openai/gpt-6: The remote-plugin caveat in the Conformance Statement concerns Custom Validator hosting, not the five built-in Validators assessed here. |
| CT-ASM-011 | PASS |  |
| CT-ASM-012 | PASS |  |
| CT-ASM-013 | PASS |  |
| CT-ASM-014 | PASS | route: built-in schema Validator, target artifacts.cts-absent |
| CT-ASM-015 | PASS |  |
| CT-ASM-016 | PASS |  |
| CT-ASM-017 | PASS | review asm-017-cr2-2 by reviewer://openai/gpt-6: none |
| CT-ASM-018 | NOT_APPLICABLE | the engine offers no re-check of a Validator on stored Evidence (permitted, CTS 1.2) |
| CT-ASM-019 | PASS | (a) assertions 3 |
| CT-ASM-020 | PASS | variant: expected {minimum: "one"}; the engine documents null or {} for a parameterless Custom Validator |
| CT-ASM-021 | PASS |  |
| CT-ASM-022 | PASS |  |
| CT-ASM-023 | PASS |  |
| CT-ASM-024 | PASS |  |
| CT-CFG-001 | PASS |  |
| CT-CFG-002 | PASS |  |
| CT-CFG-003 | PASS |  |
| CT-CFG-004 | PASS |  |
| CT-CFG-005 | PASS |  |
| CT-CFG-006 | PASS |  |
| CT-CFG-007 | PASS |  |
| CT-CFG-008 | PASS |  |
| CT-CFG-009 | PASS |  |
| CT-CFG-010 | PASS |  |
| CT-CFG-011 | PASS |  |
| CT-CFG-012 | PASS |  |
| CT-CFG-013 | PASS |  |
| CT-CFG-014 | PASS |  |
| CT-CFG-015 | PASS |  |
| CT-CFG-016 | PASS |  |
| CT-CFG-017 | PASS |  |
| CT-CFG-018 | PASS |  |
| CT-CFG-019 | PASS |  |
| CT-CFG-020 | PASS |  |
| CT-CFG-021 | PASS |  |
| CT-CFG-022 | PASS |  |
| CT-CFG-023 | PASS |  |
| CT-CFG-024 | PASS |  |
| CT-CFG-025.01 | PASS |  |
| CT-CFG-025.02 | PASS |  |
| CT-CFG-025.03 | PASS |  |
| CT-CFG-025.04 | PASS |  |
| CT-CFG-025.05 | PASS |  |
| CT-CFG-025.06 | PASS |  |
| CT-CFG-025.07 | PASS |  |
| CT-CFG-025.08 | PASS |  |
| CT-CFG-025.09 | PASS |  |
| CT-CFG-025.10 | PASS |  |
| CT-CFG-025.11 | PASS |  |
| CT-CFG-025.12 | PASS |  |
| CT-CFG-025.13 | PASS |  |
| CT-CFG-025.14 | PASS |  |
| CT-CFG-025.15 | PASS |  |
| CT-CFG-025.16 | PASS |  |
| CT-CFG-025.17 | PASS |  |
| CT-CFG-025.18 | PASS |  |
| CT-CFG-025.19 | PASS |  |
| CT-CFG-025.20 | PASS |  |
| CT-CFG-025.21 | PASS |  |
| CT-CFG-025.22 | PASS |  |
| CT-CFG-025.23 | PASS |  |
| CT-CFG-025.24 | NOT_APPLICABLE | capability dataset_mechanism:edge_cases is not claimed |
| CT-CFG-025.25 | PASS |  |
| CT-CFG-026 | PASS |  |
| CT-CFG-027 | PASS |  |
| CT-CFG-028 | PASS | four mechanisms and source: synthetic, each rejected |
| CT-CFG-029.01 | PASS | rejected: {"detail": "Scenario 's-extra-2' references Dataset 'absent@1' which cannot be resolved"} |
| CT-CFG-029.02 | PASS | rejected: {"detail": "Quality Gate 'semantic-gate' aggregate 'semantic' has no non-Seeded-Control clause in Project 'cts-r26122210 |
| CT-CFG-029.03 | PASS | rejected: {"detail": "Invalid contract composition for Scenario 's-greeting' in Suite 'cts-suite': Policy composition conflict: lo |
| CT-CFG-029.04 | PASS | rejected: {"detail": "Quality Gate 'operational-gate' aggregate 'operational' has no non-Seeded-Control clause in Project 'cts-r26 |
| CT-CFG-029.05 | PASS | rejected: {"detail": "Quality Gate 'functional-gate' aggregate 'operational' has no non-Seeded-Control clause in Project 'cts-r261 |
| CT-CFG-029.06 | PASS | rejected: {"detail": "Independent Oracle violation: Judge model 'cts-scripted-judge@1' MUST NOT be identical to Environment 'cts-e |
| CT-CFG-029.07 | PASS | rejected: {"detail": "Dataset 'ds-3@1' base_dataset 'absent@1' cannot be resolved in this Project (B.3 Dataset reference)"} |
| CT-CFG-029.08 | PASS | rejected: {"detail": "1 validation error for Project\nsuites.0.scenarios\n  List should have at least 1 item after validation, not |
| CT-CFG-029.09 | PASS | rejected: {"detail": "Seeded Control 's-control' reference Oracle MUST be independent of tested Oracle"} |
| CT-CFG-030 | PASS |  |
| CT-DEC-001 | PASS |  |
| CT-DEC-002 | PASS |  |
| CT-DEC-003 | PASS |  |
| CT-DEC-004 | PASS |  |
| CT-DEC-005 | PASS |  |
| CT-DEC-006 | PASS |  |
| CT-DEC-007 | PASS |  |
| CT-DEC-008 | PASS |  |
| CT-DEC-009 | PASS | review dec-009-cr2-1 by reviewer://openai/gpt-6: none |
| CT-DEC-010 | PASS |  |
| CT-DEC-011 | PASS |  |
| CT-DEC-012 | PASS |  |
| CT-DEC-013 | PASS |  |
| CT-DEC-014 | PASS |  |
| CT-DEC-015 | PASS |  |
| CT-DEC-016 | PASS |  |
| CT-DEC-017 | PASS |  |
| CT-DEC-018 | PASS |  |
| CT-DEC-019 | PASS |  |
| CT-DEC-020 | PASS |  |
| CT-DEC-021 | PASS | review dec-021-cr2-1 by reviewer://openai/gpt-6: No interval or margin-of-error figure was reported in either configuration's GateResults or Reports. |
| CT-DEC-022 | PASS |  |
| CT-DEC-023 | PASS |  |
| CT-DEC-024 | PASS |  |
| CT-DEC-025 | PASS |  |
| CT-DEC-026 | PASS |  |
| CT-DEC-027 | PASS |  |
| CT-DEC-028 | PASS |  |
| CT-DEC-029 | PASS | review dec-029-cr2-3 by reviewer://openai/gpt-6: none |
| CT-DEC-030 | PASS |  |
| CT-DEC-031 | PASS |  |
| CT-DSR-001 | PASS | all 3 variants rejected; the complete one loads |
| CT-DSR-002 | PASS | all 6 variants rejected; the complete one loads |
| CT-DSR-003 | PASS | both Executions sent Gen-1; ds-gen@1.0.0 unchanged; second generation accepted, new version 1.0.1 with rows [{'id': 'gen-2', 'variables': {'query': 'Gen-2'}}]; versions ['1.0.0'] -> ['1.0.0', '1.0.1'] |
| CT-DSR-004 | PASS | loaded without prompt; the subject received the captured Prompt, Hello |
| CT-DSR-005 | PASS | the generation was reported as failed (502: {"detail": "Dataset generation returned invalid or duplicate Rows"}); no ds-gen@2.0.0 (versions ['1.0.0']) |
| CT-DSR-006 | PASS | the variant was rejected (422: {"detail": "Scenario 's-greeting' must omit prompt for a production_replay Dataset"}); CT-DSR-004's configuration loads |
| CT-EXE-001 | PASS |  |
| CT-EXE-002 | PASS |  |
| CT-EXE-003 | PASS |  |
| CT-EXE-004 | PASS |  |
| CT-EXE-005 | PASS |  |
| CT-EXE-006 | PASS |  |
| CT-EXE-007 | PASS |  |
| CT-EXE-008 | PASS |  |
| CT-EXE-009 | PASS | review exe-009-cr2-1 by reviewer://openai/gpt-6: none |
| CT-EXE-010 | PASS |  |
| CT-EXE-011 | PASS |  |
| CT-EXE-012 | PASS | 1: 224 ms recorded, 200 ms at the harness, fail; 2: 37 ms recorded, 0 ms at the harness, pass |
| CT-HRV-001 | PASS |  |
| CT-HRV-002 | PASS |  |
| CT-HRV-003 | PASS | budget 15 s; review_timeout 1s |
| CT-HRV-004 | PASS |  |
| CT-HRV-005 | PASS | review_timeout 2s, so that the early attempt lands before it |
| CT-HRV-006 | PASS |  |
| CT-MJG-001 | PASS |  |
| CT-MJG-002 | PASS |  |
| CT-MJG-003 | PASS |  |
| CT-MJG-004 | PASS |  |
| CT-MJG-005 | PASS |  |
| CT-MJG-006 | PASS |  |
| CT-MJG-007 | PASS | members keep 0.9 each; agreement reported separately as 0.6666666666666666; the Inspection half is for a reviewer |
| CT-MJG-008 | PASS |  |
| CT-MJG-009 | PASS |  |
| CT-MJG-010 | PASS |  |
| CT-MJG-011 | PASS |  |
| CT-MJG-012 | PASS |  |
| CT-PLG-001 | PASS | cts-flaky was called 2 times on the same input and rejected (422: {"detail": "Validator Plugin output varied on the fixed repeatability probe"}); cts-len registered |
| CT-PLG-002 | PASS | review plg-002-cr2-1 by reviewer://google/gemini: none |
| CT-PLG-003 | PASS | (a) cts-probe received exactly the five logical inputs and returned pass, naming cts-probe@ct-plg-003-90d563; transport headers seen, not compared: none beyond the usual. (b) oracle_unavailable with verdict null; the Judge was not called |
| CT-PLG-004 | PASS | Results and Baselines unchanged; the cts-len Result still names cts-len@ct-plg-004-c16e69 |
| CT-PLG-005 | PASS | review plg-005-cr2-2 by reviewer://google/gemini: No separate harness log file is included beyond CT-PLG-005-003.json and CT-PLG-005-004.json, and no ten-run execution occurred because registration was refused with HTTP 422; no material ambiguity pre |
| CT-PLG-006 | PASS | ds-plugin has version 1.0.0 and a Scenario references it as ds-plugin@1.0.0; row Plugin-1 present |
| CT-PLG-007 | PASS | review plg-007-cr2-1 by reviewer://google/gemini: none |
| CT-PLG-008 | PASS | (a) pass, Confidence 0.90, naming the plugin and version; (b) oracle_unavailable, verdict null |
| CT-REL-001 | PASS |  |
| CT-REL-002 | PASS |  |
| CT-REL-003 | PASS |  |
| CT-REL-004 | PASS | the engine takes no GateResults from the request; every decision carries every applicable Gate, so an incomplete one cannot be submitted |
| CT-REL-005 | PASS |  |
| CT-REL-006 | PASS |  |
| CT-REL-007 | PASS |  |
| CT-REL-008 | PASS |  |
| CT-REL-009 | PASS |  |
| CT-REL-010 | PASS | first rejection: {"detail": "Scoped configuration changed since Snapshot"} |
| CT-REL-011 | PASS | rejection: {"detail": "Scoped configuration changed since Snapshot"} |
| CT-REL-012 | PASS |  |
| CT-REL-013 | PASS | inline Contract keyed 'scenario:cts-suite/s-greeting' |
| CT-REL-014 | PASS | evaluation 1's GateResult, as returned, keeps threshold 1.0 |
| CT-REL-015 | PASS |  |
| CT-REL-016 | PASS |  |
| CT-REL-017 | PASS |  |
| CT-REL-018 | PASS |  |
| CT-REL-019 | PASS | SA-CI's owner (P-RELEASE) is not retrievable through the API (no GET for Principals); left to Inspection |
| CT-REL-020 | PASS | approver and review reference sent as the engine's documented headers |
| CT-REL-021 | PASS | cts-approver is the Role holding baseline_approve |
| CT-REL-022 | PASS | the deletion was rejected (409) |
| CT-REL-023 | PASS | review rel-023-cr2-1 by reviewer://openai/gpt-6: The chain is complete through the stored Conversation; the Results, Execution, and Conversation records are all directly retrievable. |
| CT-REL-024 | PASS | run 1: the evaluation failed, the override was recorded while the pipeline waited, then the pipeline passed shown as pass_with_override (job success); run 2: functional-gate failed without an override and the pipeline failed (job failure) |
| CT-REL-025 | PASS | the review was not answered; semantic-gate fail; the pipeline failed after 47.223 s (timeout 45 s, budget 75 s); job failure |
| CT-REL-026 | PASS |  |
| CT-REL-027 | PASS | review rel-027-cr2-1 by reviewer://openai/gpt-6: The run extract also lists `core` in `capabilities_claimed_in_the_run`; §10 says core is implicit and not listed as an identifier, which is consistent with the YAML Conformance Statement itself. |
| CT-REL-028 | PASS |  |
| CT-REL-029 | PASS | (a) the Report generated after the override |
| CT-REL-030 | PASS |  |
| CT-REL-031 | PASS | the engine offers no modifying operation; PUT and PATCH tried |
| CT-REL-032 | PASS | approved_by and approval_role are set by the engine, not sent |
| CT-REL-033 | PASS | A.12 gives the decision no Principal-kind field; SA-CI is identified as a Service Account in the audit log and the decision carries release_policy. Personal name or e-mail: Inspection |
| CT-REL-034 | PASS | no deletion operation succeeded; Contract version 1 recovered from the Baseline's frozen copy |
| CT-REL-035 | PASS | low_confidence summed over its per-Scenario entries |
| CT-REL-036 | NOT_APPLICABLE | review rel-036-cr2-2 by reviewer://openai/gpt-6: No KPIs are offered. Report Metrics and their individual Result traceability are present, but they do not constitute a KPI-to-Metric relationship. |
| CT-REL-037 | PASS | review rel-037-cr2-1 by reviewer://google/gemini-2.5-pro: none |
| CT-REL-038 | PASS | 6 entries; actions execute, release_decide |
| CT-REL-039 | NOT_APPLICABLE | the Conformance Statement says the engine binds no Project or Suite to Teams (CTS 1.2) |
| CT-RUI-001 | NOT_APPLICABLE | capability reference_ui is not claimed |
| CT-RUI-002 | NOT_APPLICABLE | capability reference_ui is not claimed |
| CT-RUI-003 | NOT_APPLICABLE | capability reference_ui + multi_judge is not claimed |
| CT-RUI-004 | NOT_APPLICABLE | capability reference_ui is not claimed |
| CT-SCT-001 | PASS |  |
| CT-SCT-002 | PASS |  |
| CT-SCT-003 | PASS | both Scenarios send 'Hello'; the harness answers the first call (the control, which runs first) with SR-BYE |
| CT-SCT-004 | PASS |  |
| CT-SCT-005 | PASS |  |
| CT-SCT-006 | PASS |  |
| CT-SCT-007 | PASS |  |
| CT-SCT-008 | PASS | fresh controls run in a separate Suite of the same Project, bound to @2 |
| CT-SCT-009 | PASS |  |
| CT-SCT-010 | PASS |  |
| CT-SCT-011 | PASS |  |
| CT-SCT-012 | PASS | the control runs first; the harness answers the first subject call as the control |
| CT-SCT-013 | PASS |  |
| CT-SCT-014 | PASS | fresh controls run in a separate Suite of the same Project, bound to @2 |
| CT-SCT-015 | PASS |  |
| CT-SCT-016 | PASS | the two calls have the same fields and content apart from the Conversation and identifiers |
| CT-SDK-001 | PASS | review sdk-001-cr2-1 by reviewer://google/gemini: none |
| CT-SDK-002 | PASS | 3 tests through REST and through the SDK of python: same outcomes, same statuses, same recorded Results and GateResults |
| CT-TTP-001 | PASS | regression-gate failed (value 0.5, reasons ['threshold']); both Executions record the same configuration |
| CT-TTP-002 | PASS | review ttp-002-cr2-1 by reviewer://google/gemini-2.5-flash: none |

Report verification: OK
