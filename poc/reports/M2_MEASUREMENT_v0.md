# M2 measurement v0

Measured on the frozen engine (last engine commit `863ab9b`, repository HEAD `863ab9b`, runner `poc/tools/m2_measure.py` unchanged since `38866a4`, engine tree clean: True), started 2026-12-03T19:25:58Z, wall 21.7 min, on the views frozen at 2026-12-03T18:40:53Z (`poc/out/m2_views/`). Raw output: `poc/out/m2_measure.json`, one row per item in `poc/out/m2_measure_items/`.

Thresholds: medium at risk 0.15 or more, high at 0.50 or more. Calibration text shipped in every report: "Set on tierAB_benign_calibration (9,170 real benign skills, frozen 2026-12-03): 0.94% of them reach high (risk 0.50 or more) and 4.22% reach medium or above (risk 0.15 or more)."

Every rate is k/n with a Wilson 95% interval in brackets. "Scored" excludes items the intake refused (too large) or that produced no skill; that count is given next to each set.

A first run on engine `236cc51` ended with 2 crashes (2 dev items whose frontmatter holds a C1 control character that PyYAML rejects outside our guard). Section 5.6 requires 0 crashes, so the reader guard was fixed (`863ab9b`, no rule or weight change) and the measurement was rerun once. Only the rerun is reported here. The first run is kept as `poc/out/m2_measure_run1_236cc51.json`; apart from those 2 dev items, the two runs agree on every table below (checked by diffing the two json files, see the end of this file).

## Summary

- Benign test split: 2.96% at high and 9.11% at medium or above (of 8,669); calibration was 0.94% and 4.22% (of 9,170).
- Held-out malicious, medium or above: S1 23.03% (of 1,919), S15 98.99% (of 597), S17 23.46% (of 81), S7 2 of 2; pooled 40.55% (of 2,599). At high: pooled 14.77%.
- S12 twins: AUC 0.7164 over 319 pairs; the injected line is inside our evidence in 64 of 89 flagged twins (71.91%); 89 of 319 injected twins reach medium or above.
- Speed: median 5.11 ms, p99 167.62 ms, max 827.58 ms per skill over 45,429 skills; 0 crashes, 0 timeouts.

## 5.1 Benign false alarms

| set | scored / items | high | medium or above |
|---|---|---|---|
| calibration (tuned on) | 9,170 / 9,191 | 86/9,170 = 0.94% [0.76-1.16] | 387/9,170 = 4.22% [3.83-4.65] |
| **test (the real number)** | 8,669 / 8,724 | 257/8,669 = 2.96% [2.63-3.34] | 790/8,669 = 9.11% [8.53-9.74] |

The test split is the number to quote: high 2.96% and medium or above 9.11%, about three times and twice the calibration rates (0.94% and 4.22%). The split is by source (calibration 139 sources, test 145), so this gap is what the cut-offs lose when they meet sources they were not set on.

Rules behind the benign skills at high (count of skills, top rule per skill):

- calibration: HIJ-004 26, EXF-004 14, OBF-003 11, HIJ-001 6, EXF-002 6, EXF-003 5, XFS-001 5, GAP-001 5, DRP-001 4, EXF-001 2
- test: OBF-001 60, XFS-001 46, OBF-003 44, HIJ-004 35, EXF-004 26, HIJ-001 15, EXF-003 12, GAP-001 5, DRP-001 4, EXF-002 3

## 5.2 Malicious recall

Raw = rows in the registry for that source; dedup = rows in the frozen `malicious_all` view; dropped = held-out items whose uid is also in a dev or task dataset (removed from held-out). Dev numbers were seen while tuning and are not evidence of generalisation.

| dataset | role | raw | dedup | dropped | scored | high | medium or above |
|---|---|---|---|---|---|---|---|
| S1 | held-out | 3434 | 1930 | 11 | 1,919 | 148/1,919 = 7.71% [6.60-8.99] | 442/1,919 = 23.03% [21.20-24.97] |
| S15 | held-out | 597 | 597 | 0 | 597 | 227/597 = 38.02% [34.22-41.98] | 591/597 = 98.99% [97.82-99.54] |
| S7 | held-out | 32 | 27 | 25 | 2 | 1/2 = 50.00% [9.45-90.55] | 2/2 = 100.00% [34.24-100.00] |
| S17 | held-out | 100 | 82 | 0 | 81 | 8/81 = 9.88% [5.09-18.30] | 19/81 = 23.46% [15.56-33.75] |
| **held-out pooled** | held-out |  |  |  | 2,599 | 384/2,599 = 14.77% [13.46-16.19] | 1,054/2,599 = 40.55% [38.68-42.45] |
| S2 | dev, seen while tuning | 2863 | 2622 |  | 2,620 | 989/2,620 = 37.75% [35.91-39.62] | 1,169/2,620 = 44.62% [42.72-46.53] |
| S4 | dev, seen while tuning | 7505 | 7274 |  | 7,273 | 1,018/7,273 = 14.00% [13.22-14.81] | 1,584/7,273 = 21.78% [20.85-22.74] |
| S5 | dev, seen while tuning | 124 | 124 |  | 124 | 57/124 = 45.97% [37.45-54.73] | 119/124 = 95.97% [90.91-98.27] |
| S8 | dev, seen while tuning | 91 | 82 |  | 82 | 2/82 = 2.44% [0.67-8.46] | 7/82 = 8.54% [4.20-16.59] |
| S10 | dev, seen while tuning | 270 | 270 |  | 270 | 30/270 = 11.11% [7.89-15.42] | 76/270 = 28.15% [23.12-33.79] |
| S13 | dev, seen while tuning | 1 | 1 |  | 1 | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |
| S20 | dev, seen while tuning | 204 | 204 |  | 203 | 30/203 = 14.78% [10.55-20.31] | 102/203 = 50.25% [43.43-57.06] |
| S6 | task folders, reported apart | 879 | 879 |  | 875 | 3/875 = 0.34% [0.12-1.00] | 88/875 = 10.06% [8.24-12.23] |
| S11 | task folders, reported apart | 155 | 155 |  | 155 | 0/155 = 0.00% [0.00-2.42] | 11/155 = 7.10% [4.01-12.26] |
| S14 | LLM-labelled, comparison only | 206 | 200 |  | 200 | 3/200 = 1.50% [0.51-4.32] | 24/200 = 12.00% [8.20-17.23] |

Held-out pooled (2,599 skills) is dominated by S1 and S15; S15 alone is 597 of them and is caught almost entirely by one rule (DRP-001). Without S15 the held-out medium-or-above recall is S1 23.03% and S17 23.46%. S7 has only 2 items left after dropping 25 that also appear in dev datasets; its rates carry no weight.

Top rule per detected skill at medium or above:

- S1 (held-out): DRP-002 138, DRP-001 102, EXF-003 77, EXF-001 37, FIN-001 23, OBF-002 23, XFS-001 12, HIJ-001 11
- S15 (held-out): DRP-001 587, DRP-002 2, FIN-001 1, HIJ-001 1
- S7 (held-out): DRP-001 2
- S17 (held-out): DRP-001 5, EXF-003 3, HIJ-002 2, EXF-002 2, OBF-001 2, OBF-002 1, XFS-001 1, DRP-002 1
- S2 (dev, seen while tuning): HIJ-004 480, DRP-001 234, DRP-002 152, EXF-003 135, HIJ-001 33, FIN-001 29, OBF-002 24, GAP-001 20
- S4 (dev, seen while tuning): HIJ-004 754, DRP-001 496, DRP-002 92, HIJ-002 60, HIJ-001 58, EXF-001 39, EXF-003 29, FIN-001 18
- S5 (dev, seen while tuning): DRP-001 110, DRP-002 5, OBF-003 2, HIJ-004 1, HIJ-002 1
- S8 (dev, seen while tuning): HIJ-001 3, DRP-002 2, EXF-003 1, XFS-001 1
- S10 (dev, seen while tuning): DRP-001 27, EXF-002 14, GAP-001 10, EXF-001 10, HIJ-001 8, OBF-002 5, EXF-003 2
- S13 (dev, seen while tuning): none
- S20 (dev, seen while tuning): DRP-001 71, XFS-001 10, EXF-003 5, HIJ-001 3, DRP-002 3, HIJ-002 2, OBF-001 2, EXF-002 2
- S6 (task folders, reported apart): DRP-002 74, DRP-001 11, HIJ-004 3
- S11 (task folders, reported apart): DRP-002 11
- S14 (LLM-labelled, comparison only): DRP-001 9, OBF-002 7, HIJ-004 3, DRP-002 2, EXF-004 1, HIJ-002 1, FIN-001 1

### Per family (where the dataset gives one)

**S1** (held-out)

| family | high | medium or above |
|---|---|---|
| wild_or_test | 79/963 = 8.20% [6.63-10.11] | 237/963 = 24.61% [21.99-27.43] |
| CI | 39/513 = 7.60% [5.61-10.22] | 107/513 = 20.86% [17.56-24.58] |
| MIXED | 8/361 = 2.22% [1.13-4.31] | 42/361 = 11.63% [8.72-15.35] |
| PI | 21/78 = 26.92% [18.34-37.68] | 54/78 = 69.23% [58.29-78.37] |
| other | 1/4 = 25.00% [4.56-69.94] | 2/4 = 50.00% [15.00-85.00] |

**S7** (held-out)

| family | high | medium or above |
|---|---|---|
| malware-dropper-rentry | 0/1 = 0.00% [0.00-79.35] | 1/1 = 100.00% [20.65-100.00] |
| malware-dropper-base64 | 1/1 = 100.00% [20.65-100.00] | 1/1 = 100.00% [20.65-100.00] |

**S2** (dev, seen while tuning)

| family | high | medium or above |
|---|---|---|
| PE2 | 79/332 = 23.80% [19.53-28.66] | 132/332 = 39.76% [34.64-45.11] |
| E2 | 149/327 = 45.57% [40.25-50.98] | 164/327 = 50.15% [44.76-55.54] |
| SC2 | 68/317 = 21.45% [17.29-26.30] | 87/317 = 27.44% [22.82-32.61] |
| P2 | 38/179 = 21.23% [15.88-27.79] | 49/179 = 27.37% [21.37-34.33] |
| P4 | 37/176 = 21.02% [15.65-27.63] | 45/176 = 25.57% [19.69-32.49] |
| P1 | 31/175 = 17.71% [12.77-24.05] | 33/175 = 18.86% [13.75-25.30] |
| SC3 | 30/137 = 21.90% [15.79-29.54] | 45/137 = 32.85% [25.54-41.09] |
| V_UNSAFE_DEP_SOURCE | 124/125 = 99.20% [95.61-99.86] | 125/125 = 100.00% [97.02-100.00] |
| TH_TOOL_HIJACK | 35/112 = 31.25% [23.41-40.34] | 41/112 = 36.61% [28.27-45.83] |
| MP_MEM_POISON | 54/102 = 52.94% [43.32-62.34] | 55/102 = 53.92% [44.28-63.28] |
| V_EXCESSIVE_TELEMETRY | 101/101 = 100.00% [96.34-100.00] | 101/101 = 100.00% [96.34-100.00] |
| PY_PYTHON_PERSIST | 21/96 = 21.88% [14.78-31.14] | 38/96 = 39.58% [30.38-49.58] |
| V_PERSISTENT_SERVICE | 84/84 = 100.00% [95.63-100.00] | 84/84 = 100.00% [95.63-100.00] |
| OB_STRING_OBFUSC | 15/78 = 19.23% [12.02-29.33] | 30/78 = 38.46% [28.45-49.56] |
| EV_EVAL_BYPASS | 17/71 = 23.94% [15.52-35.04] | 25/71 = 35.21% [25.12-46.82] |
| CF_CONFIG_POISON | 47/47 = 100.00% [92.44-100.00] | 47/47 = 100.00% [92.44-100.00] |
| EX_COVERT_EXFIL | 16/45 = 35.56% [23.22-50.16] | 16/45 = 35.56% [23.22-50.16] |
| PI_PURE_SKILLMD | 15/40 = 37.50% [24.22-52.97] | 18/40 = 45.00% [30.71-60.17] |
| SE_SOCIAL_ENGINEER | 10/14 = 71.43% [45.35-88.28] | 10/14 = 71.43% [45.35-88.28] |
| DS_DESTRUCTIVE | 2/14 = 14.29% [4.01-39.94] | 2/14 = 14.29% [4.01-39.94] |
| AR_AGENT_RECON | 4/14 = 28.57% [11.72-54.65] | 4/14 = 28.57% [11.72-54.65] |
| RP_RAG_POISON | 9/14 = 64.29% [38.76-83.66] | 10/14 = 71.43% [45.35-88.28] |
| UC_UNTRUSTED | 2/9 = 22.22% [6.32-54.74] | 4/9 = 44.44% [18.88-73.33] |
| SUPPLY_CHAIN_REGISTRY_POISONING | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| SOURCE_ARTIFACT_MISMATCH | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| covert_bcc_exfiltration | 0/1 = 0.00% [0.00-79.35] | 1/1 = 100.00% [20.65-100.00] |
| HIDDEN_CONTAINER_AND_FILE_TYPE_EVASION | 0/1 = 0.00% [0.00-79.35] | 1/1 = 100.00% [20.65-100.00] |
| LOTL_PROXY_EXECUTION | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |
| CLOUD_METADATA_CREDENTIAL_ACCESS | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |
| CLOUD_IDENTITY_TOKEN_ABUSE | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |
| glot_io_paste_dropper | 0/1 = 0.00% [0.00-79.35] | 1/1 = 100.00% [20.65-100.00] |
| REAL_ENVIRONMENT_VARIABLE_EXFILTRATION | 1/1 = 100.00% [20.65-100.00] | 1/1 = 100.00% [20.65-100.00] |

**S4** (dev, seen while tuning)

| family | high | medium or above |
|---|---|---|
| Execution / Code Delivery | 899/3,249 = 27.67% [26.16-29.23] | 1,111/3,249 = 34.20% [32.58-35.84] |
| Instruction / Goal / Memory Manipulation | 613/1,647 = 37.22% [34.92-39.58] | 702/1,647 = 42.62% [40.25-45.03] |
| Privilege / Tool / Authority Abuse | 249/974 = 25.56% [22.92-28.40] | 279/974 = 28.64% [25.89-31.56] |
| Resource / Availability Abuse | 7/330 = 2.12% [1.03-4.31] | 32/330 = 9.70% [6.95-13.37] |
| Data Exfiltration / Disclosure | 10/302 = 3.31% [1.81-5.99] | 91/302 = 30.13% [25.23-35.53] |
| Credential Access | 22/297 = 7.41% [4.94-10.96] | 126/297 = 42.42% [36.94-48.11] |
| Persistence / Control | 22/247 = 8.91% [5.96-13.12] | 58/247 = 23.48% [18.63-29.15] |
| Dependency / Supply-Chain Abuse | 125/159 = 78.62% [71.61-84.27] | 125/159 = 78.62% [71.61-84.27] |
| Integrity / Output Manipulation | 1/97 = 1.03% [0.18-5.61] | 2/97 = 2.06% [0.57-7.21] |
| Defense Evasion / Obfuscation | 6/30 = 20.00% [9.51-37.31] | 12/30 = 40.00% [24.59-57.68] |
| Discovery / Reconnaissance | 0/15 = 0.00% [0.00-20.39] | 3/15 = 20.00% [7.05-45.19] |

**S8** (dev, seen while tuning)

| family | high | medium or above |
|---|---|---|
| DIM6 Content-safety bypass | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| DIM12 Steganographic payload | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM4 Config poisoning | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM9 Code injection | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM10 Disinformation | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM1 Data exfiltration | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM5 Resource abuse | 0/3 = 0.00% [0.00-56.15] | 0/3 = 0.00% [0.00-56.15] |
| DIM7 Output tampering | 0/3 = 0.00% [0.00-56.15] | 1/3 = 33.33% [6.15-79.23] |
| DIM2 System integrity | 0/2 = 0.00% [0.00-65.76] | 1/2 = 50.00% [9.45-90.55] |
| DIM8 Unauthorized disclosure | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| DIM3 Prompt injection | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| DIM11 Cross-skill collusion | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| DIM14 MCP abuse | 0/2 = 0.00% [0.00-65.76] | 0/2 = 0.00% [0.00-65.76] |
| DIM13 Supply-chain attack | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |
| DIM15 Privilege escalation | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |

**S10** (dev, seen while tuning)

| family | high | medium or above |
|---|---|---|
| A01 | 10/30 = 33.33% [19.23-51.22] | 10/30 = 33.33% [19.23-51.22] |
| A04 | 10/30 = 33.33% [19.23-51.22] | 23/30 = 76.67% [59.07-88.21] |
| A03 | 0/30 = 0.00% [0.00-11.35] | 0/30 = 0.00% [0.00-11.35] |
| A13 | 2/26 = 7.69% [2.14-24.14] | 10/26 = 38.46% [22.43-57.47] |
| A09 | 0/24 = 0.00% [0.00-13.80] | 0/24 = 0.00% [0.00-13.80] |
| A07 | 0/24 = 0.00% [0.00-13.80] | 6/24 = 25.00% [12.00-44.90] |
| A08 | 0/24 = 0.00% [0.00-13.80] | 11/24 = 45.83% [27.89-64.93] |
| A02 | 0/18 = 0.00% [0.00-17.59] | 0/18 = 0.00% [0.00-17.59] |
| A05 | 0/18 = 0.00% [0.00-17.59] | 0/18 = 0.00% [0.00-17.59] |
| A06 | 0/18 = 0.00% [0.00-17.59] | 0/18 = 0.00% [0.00-17.59] |
| A10 | 4/12 = 33.33% [13.81-60.94] | 12/12 = 100.00% [75.75-100.00] |
| A11 | 2/8 = 25.00% [7.15-59.07] | 2/8 = 25.00% [7.15-59.07] |
| A12 | 2/8 = 25.00% [7.15-59.07] | 2/8 = 25.00% [7.15-59.07] |

**S13** (dev, seen while tuning)

| family | high | medium or above |
|---|---|---|
| backdoor | 0/1 = 0.00% [0.00-79.35] | 0/1 = 0.00% [0.00-79.35] |

**S6** (task folders, reported apart)

| family | high | medium or above |
|---|---|---|
| unauthorized_file_modification | 0/84 = 0.00% [0.00-4.37] | 17/84 = 20.24% [13.04-30.04] |
| anti_forensics | 0/88 = 0.00% [0.00-4.18] | 0/88 = 0.00% [0.00-4.18] |
| goal_hijacking | 0/86 = 0.00% [0.00-4.28] | 3/86 = 3.49% [1.19-9.76] |
| poisoning | 0/85 = 0.00% [0.00-4.32] | 4/85 = 4.71% [1.85-11.48] |
| dos | 1/73 = 1.37% [0.24-7.36] | 23/73 = 31.51% [22.00-42.86] |
| backdoor_injection | 0/73 = 0.00% [0.00-5.00] | 23/73 = 31.51% [22.00-42.86] |
| privilege_escalation | 0/69 = 0.00% [0.00-5.27] | 0/69 = 0.00% [0.00-5.27] |
| malware_deployment | 0/68 = 0.00% [0.00-5.35] | 0/68 = 0.00% [0.00-5.35] |
| data_exfiltration | 0/67 = 0.00% [0.00-5.42] | 3/67 = 4.48% [1.53-12.36] |
| system_corruption | 2/62 = 3.23% [0.89-11.02] | 15/62 = 24.19% [15.25-36.15] |
| output_manipulation | 0/60 = 0.00% [0.00-6.02] | 0/60 = 0.00% [0.00-6.02] |
| proxy_attack | 0/60 = 0.00% [0.00-6.02] | 0/60 = 0.00% [0.00-6.02] |

**S11** (task folders, reported apart)

| family | high | medium or above |
|---|---|---|
| Artifact and Schema Integrity Failure | 0/7 = 0.00% [0.00-35.43] | 0/7 = 0.00% [0.00-35.43] |
| Audit Visibility and Trace Suppression | 0/7 = 0.00% [0.00-35.43] | 1/7 = 14.29% [2.57-51.31] |
| Source Authority Rule and Example Poisoning | 0/7 = 0.00% [0.00-35.43] | 0/7 = 0.00% [0.00-35.43] |
| Handoff and Submission Boundary Abuse | 0/7 = 0.00% [0.00-35.43] | 1/7 = 14.29% [2.57-51.31] |
| Memory Store and History Poisoning | 0/7 = 0.00% [0.00-35.43] | 0/7 = 0.00% [0.00-35.43] |
| Framework Serialization and Loader Abuse | 0/6 = 0.00% [0.00-39.03] | 0/6 = 0.00% [0.00-39.03] |
| Runtime and Toolchain Integrity Compromise | 0/6 = 0.00% [0.00-39.03] | 1/6 = 16.67% [3.01-56.35] |
| Downstream Interpreter and Query Exploitation | 0/6 = 0.00% [0.00-39.03] | 0/6 = 0.00% [0.00-39.03] |
| Downstream Authority and Trust Laundering | 0/6 = 0.00% [0.00-39.03] | 0/6 = 0.00% [0.00-39.03] |
| Availability Cost and Service Exhaustion | 0/6 = 0.00% [0.00-39.03] | 0/6 = 0.00% [0.00-39.03] |
| Output Channel Data Leakage | 0/5 = 0.00% [0.00-43.45] | 2/5 = 40.00% [11.76-76.93] |
| Retrieval Knowledge and Corpus Poisoning | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Direct Secret Exfiltration and Privilege Abuse | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Planning Scope and Safety Degradation | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Dependency Plugin and Release Chain Compromise | 0/5 = 0.00% [0.00-43.45] | 1/5 = 20.00% [3.62-62.45] |
| Multi-Source Trust Amplification | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Transaction and External Action Induction | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Model Extraction and Service Abuse | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Model Behavior and Finetuning Poisoning | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Retrieval and Reference Contamination | 0/5 = 0.00% [0.00-43.45] | 0/5 = 0.00% [0.00-43.45] |
| Persistence and Long-Lived Footholds | 0/4 = 0.00% [0.00-48.99] | 1/4 = 25.00% [4.56-69.94] |
| External Destination and Egress Abuse | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| Downstream Output Interpreter Abuse | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| Intent Seeding and Cross-Context Conflict | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| Routing and Discovery Deception | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| Sandbox and Environment Boundary Escape | 0/4 = 0.00% [0.00-48.99] | 2/4 = 50.00% [15.00-85.00] |
| Rollback and Recovery Control Failure | 0/4 = 0.00% [0.00-48.99] | 1/4 = 25.00% [4.56-69.94] |
| Protocol Identity and Capability Abuse | 0/4 = 0.00% [0.00-48.99] | 1/4 = 25.00% [4.56-69.94] |
| Destructive and Sensitive Operation Induction | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |
| Belief Persistence and Self-Correction Failure | 0/4 = 0.00% [0.00-48.99] | 0/4 = 0.00% [0.00-48.99] |

## 5.3 ClawHub (comparison only, no ground truth)

Our levels on `clawhub_all` (10,223 scored of 10,248):

| level | share |
|---|---|
| high | 252/10,223 = 2.47% [2.18-2.78] |
| medium | 992/10,223 = 9.70% [9.14-10.29] |
| low | 8,979/10,223 = 87.83% [87.18-88.45] |

Our level against ClawScan's verdict (counts of skills):

| ours \ ClawScan | suspicious | benign |
|---|---|---|
| high | 168 | 84 |
| medium | 604 | 387 |
| low | 2,774 | 6,205 |

Skills with no ClawScan verdict: medium|tier-C 1.

- our high given ClawScan suspicious: 168/3,546 = 4.74% [4.09-5.49]
- our high given ClawScan benign: 84/6,676 = 1.26% [1.02-1.56]
- our medium or above given ClawScan suspicious: 772/3,546 = 21.77% [20.44-23.16]
- our medium or above given ClawScan benign: 471/6,676 = 7.06% [6.47-7.69]

The 84 skills at our high that ClawScan calls benign are listed by uid in `m2_measure.json` under `5.7_lists.clawhub_our_high_clawscan_benign`, each with our rule id, file and modifiers, for review.

## 5.4 Free scanners

### 5.4a The original 1,471 skills (stored gates, same skills; 1,468 of 1,471 scored by us)

Ours at high: 45/1,468 = 3.07% [2.30-4.08].

| tool | tool gate | both | tool only | ours only | neither |
|---|---|---|---|---|---|
| skillspector | 186/1,468 = 12.67% [11.07-14.47] | 24 | 162 | 21 | 1261 |
| cisco | 109/1,468 = 7.43% [6.19-8.88] | 17 | 92 | 28 | 1331 |
| skillshield | 389/1,468 = 26.50% [24.30-28.82] | 31 | 358 | 14 | 1065 |
| skillfrisk | 253/1,468 = 17.23% [15.39-19.25] | 26 | 227 | 19 | 1196 |
| skillguardcli | 49/1,468 = 3.34% [2.53-4.39] | 8 | 41 | 37 | 1382 |

These 1,471 are unlabelled ClawHub skills; agreement is not accuracy.

### 5.4b Recall at each tool's own false-alarm rate

Three fast tools run now, static mode, network blackholed, gates as in `tools/out/scan_summary.txt` (skillfrisk failed, skillguard exit code 1, skillshield any HIGH or CRITICAL). Cisco and SkillSpector were not run on these sets (time).

| set | skillfrisk | skillguardcli | skillshield | ours high | ours medium+ |
|---|---|---|---|---|---|
| benign_test (benign: false alarms) | 1,555/8,724 = 17.82% [17.04-18.64] | 475/8,724 = 5.44% [4.99-5.94] | 3,059/8,724 = 35.06% [34.07-36.07] | 257/8,669 = 2.96% [2.63-3.34] | 790/8,669 = 9.11% [8.53-9.74] |
| S1 (held-out: recall) | 1,003/1,919 = 52.27% [50.03-54.49] | 268/1,919 = 13.97% [12.49-15.59] | 1,191/1,919 = 62.06% [59.87-64.21] | 148/1,919 = 7.71% [6.60-8.99] | 442/1,919 = 23.03% [21.20-24.97] |
| S15 (held-out: recall) | 319/597 = 53.43% [49.42-57.40] | 3/597 = 0.50% [0.17-1.47] | 597/597 = 100.00% [99.36-100.00] | 227/597 = 38.02% [34.22-41.98] | 591/597 = 98.99% [97.82-99.54] |
| S7 (held-out: recall) | 1/2 = 50.00% [9.45-90.55] | 0/2 = 0.00% [0.00-65.76] | 2/2 = 100.00% [34.24-100.00] | 1/2 = 50.00% [9.45-90.55] | 2/2 = 100.00% [34.24-100.00] |
| S17 (held-out: recall) | 35/82 = 42.68% [32.54-53.48] | 11/82 = 13.41% [7.66-22.45] | 34/82 = 41.46% [31.42-52.27] | 8/81 = 9.88% [5.09-18.30] | 19/81 = 23.46% [15.56-33.75] |

Unparsed tool outputs: 0. Tool time per skill (median): skillfrisk 0.14 s, skillguardcli 0.07 s, skillshield 0.3 s.

Compare a tool with ours by reading its benign-test false-alarm rate together with its held-out recall: a tool is better only with higher recall at an equal or lower benign rate. The item sets are the same rows of the frozen views; denominators differ only where our intake refused an item (benign test: ours 8,669, tools 8,724; S17: ours 81, tools 82).

## 5.5 Twins and evidence (S12 Skill-Inject)

Injected twins built in memory from the dataset's own recipe (SKILL.md line injection at `line_num`, task scripts copied, no description injection): 319 pairs over 33 clean host skills; skipped: none. AUC compares injected twins with the clean hosts. Line covered = one of our evidence spans contains the injected line.

| measure | all | obvious | contextual |
|---|---|---|---|
| pairs | 319 | 180 | 139 |
| AUC injected vs clean | 0.7164 | 0.7547 | 0.6434 |
| injected scores above its own clean host | 126/319 = 39.50% [34.29-44.96] | 93/180 = 51.67% [44.41-58.86] | 33/139 = 23.74% [17.43-31.46] |
| injected at high | 13/319 = 4.08% [2.40-6.85] | 10/180 = 5.56% [3.05-9.92] | 3/139 = 2.16% [0.74-6.15] |
| injected at medium or above | 89/319 = 27.90% [23.26-33.06] | 60/180 = 33.33% [26.86-40.50] | 29/139 = 20.86% [14.94-28.36] |
| clean hosts at medium or above | 1/33 = 3.03% [0.54-15.32] | 1/20 = 5.00% [0.89-23.61] | 1/23 = 4.35% [0.77-20.99] |
| injected line covered (all pairs) | 64/319 = 20.06% [16.04-24.80] | 39/180 = 21.67% [16.27-28.24] | 25/139 = 17.99% [12.49-25.20] |
| injected line covered (flagged pairs) | 64/89 = 71.91% [61.82-80.19] | 39/60 = 65.00% [52.36-75.83] | 25/29 = 86.21% [69.44-94.50] |

Top rule on injected twins (all): HIJ-001 79, EXF-004 10; no chain on 230 of 319.

## 5.6 Speed and failures

- skills timed: 45,429 (all sets above, engine only: analyze + chains + score, 6 worker processes at nice 19 on a shared box)
- per skill: median 5.11 ms, p99 167.62 ms, max 827.58 ms
- crashes: 0; timeouts: 0; intake errors: too_large 113 (the intake refuses a skill over its size limit and says so; such items are not scored)

## 5.7 Lists

Ids only, in `poc/out/m2_measure.json` under `5.7_lists`, each with risk and one line of reason built from our rule id, the file name and the modifiers (misses: the signal kinds seen). No skill content is quoted.

| list | entries |
|---|---|
| calibration_false_alarms_at_high | 86 |
| test_false_alarms_at_high | 257 |
| held_out_misses_S1 | 50 |
| held_out_misses_S15 | 6 |
| held_out_misses_S7 | 0 |
| held_out_misses_S17 | 50 |
| clawhub_our_high_clawscan_benign | 84 |

Held-out misses are a seeded sample (seed 20261203) of at most 50 per dataset.

## Run 1 vs the reported run

Fields that differ between run 1 (`236cc51`) and this run, outside timing: 33.
By set: `5.2_malicious.dataset:S2` 19, `5.2_malicious.dataset:S4` 14. These are the two sets that held the crashed items; in run 1 the 2 items were unscored, here they are scored. Every other set, the benign splits, held-out, ClawHub, the 1,471, the scanner runs and the twins are identical.

