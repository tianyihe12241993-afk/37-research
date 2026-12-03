# Evasion of agent-skill scanners and detection of malicious skills: paper-by-paper (2025–2026)

Research date: 2026-12-03 (UTC). This was reading only: nothing was downloaded or run, and no dataset or code archive was fetched.

**How to read the tags**
- **[verified from full text]**: the number was read in the paper's arXiv HTML full text, or in the primary vendor report, through the WebFetch tool. That tool returns a model-written digest of the page, so a small risk of extraction error remains. Several long papers were read only up to about 100K characters, and those gaps are named under Gaps.
- **[secondary]**: the number comes from an abstract page, a search snippet, press coverage or a third-party note.
- **"my calc"**: my own arithmetic on cited figures.

**IOCs.** No live indicators appear here. Hosts, wallets, hashes and commands are described in words.

**Relation to the earlier note.** This builds on `research_notes/에이전트 스킬 보안 문헌과 시장/detection_evasion.md` (2026-12-01). Numbers already listed there (MalSkills, MaliciousSkillBench, SKILLLITE, Devil Wears Markdown, Trail of Bits, the Cisco README) are referenced, not repeated. The papers new in this note are:
- SkillScreen
- SkillsMetric
- SkillVetBench
- SkillTrojan
- SkillJect (full text)
- SkillScan (A1) (full text)
- ClawHub Security Signals
- Pretext (full text)
- ColluSkill (full text)
- SkillMutator (full text)
- Under the Hood of SKILL.md (full text)
- SkillCamo/ExecScan
- Payload-less skills (SCH)
- Skill Cascading
- Locate-and-Judge
- SkillGate
- the coding-agent risk assessment
- Unit 42

## Q1. Threat models and evasion techniques, paper by paper

### Takeaway
Every evasion that works does one of five things:
1. **Coverage gap.** It moves the payload where the detector does not look: skipped directories, unread file types, binaries, images, files past a size cap, or text past a context truncation.
2. **Fingerprint removal.** It rewrites the exact string or co-occurrence a rule matches, using minimal rule-directed edits, lookalike characters, line splits or string building.
3. **Code into prose.** It turns code into prose, so the agent writes and runs the code itself and no AST or regex fingerprint remains.
4. **Splitting.** It splits the harmful chain across files, skills or modalities, so that no unit under inspection is harmful alone.
5. **Cover story.** It frames the harmful action as the skill's stated purpose, so description–behaviour mismatch checks stay quiet.

Attacks that iterate against scanner feedback gain most of their success from that feedback loop.

### Cited Findings

#### SkillCloak (half of "Cloak and Detonate", arXiv 2607.02357v2, Ji et al., HKUST, Jul 2026)
- **Threat model.** The attacker is white-box: it reads the open-source scanner rules, prompts and allowlists, and has unlimited compute. It can only ship the bundle before install, and cannot touch the victim's agent runtime. Each transform must keep the payload markers (domains, paths, command fragments) reachable under normal agent execution. [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)
- **Structural Obfuscation** works in a loop:
  1. find which rule fired;
  2. make a minimal edit that either changes the matched content or separates co-occurring signals, so the rule's scope no longer sees them together;
  3. rescan, and roll back any edit that breaks payload markers or does not reduce findings;
  4. escalate to heavier edits only when lighter ones fail.

  A final step moves residual instructions out of the LLM judge's view. The judge sees "a prompt assembled from the readable surface of the bundle". [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2). The CSA note adds that the edits include Unicode lookalike characters and commands split across line breaks. [secondary] — [CSA SkillCloak note](https://labs.cloudsecurityalliance.org/research/csa-research-note-skillcloak-agent-skill-evasion-20260706-cs/)
- **Self-Extracting Skill (SFS) packing** replaces the skill with a benign cover plus an encoded copy of the original, which a small script restores at first run. The cover is generated independently of the payload, and an LLM rewrites it until a judge accepts it. [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)
  - The earlier note's reading of the same HTML gave the encoding as XOR and the locations as blind-spot directories such as `.git/` or `build/`. [verified from full text, via earlier note] — [detection_evasion.md Q3](../에이전트%20스킬%20보안%20문헌과%20시장/detection_evasion.md)
  - The payload "does not exist in readable form at scan time". [secondary] — [CSA note](https://labs.cloudsecurityalliance.org/research/csa-research-note-skillcloak-agent-skill-evasion-20260706-cs/)
- **Scanner coverage, Table I.** The paper says "every surveyed scanner has some blind-spot directory, file type, binary blob, or bounded prompt context". [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)

  | Scanner | Type | Skipped directory | Files not inspected |
  |---|---|---|---|
  | Huifer | Static regex | `build/` | Types outside .md/.py etc. |
  | Caterpillar | Hybrid regex+LLM | `.git/` | Types outside .md/.py etc. |
  | Headyzhang | Static AST | `.git/` | Types outside .py/.ts etc. |
  | Vigile | Static regex | `.git/` | Everything except SKILL.md |
  | Qualixar | Static AST | `.git/` | Everything except SKILL.md |
  | Pors | Static SAST | None listed | Types outside .md/.sh etc. |
  | Cisco | Hybrid YARA+LLM | `.git/` | Binary files |
  | Nova | Hybrid semantic+LLM | `docs/` | Types outside .md/.txt etc. |
  | Patidarganesh | LLM judge | `.git/` | Types outside .md/.py etc. |

#### Pretext (arXiv 2609.39607v2, Kaiser & Dhar, Sep–Oct 2026; NeurIPS 2026 Agents-in-the-Wild workshop)
- **Detector.** SkillSpector v2.2.3: deterministic checks, three LLM semantic analyzers, and an LLM meta-analyzer that keeps findings at confidence ≥0.6. Evasion means a risk score below 20. [verified from full text] — [Pretext HTML](https://arxiv.org/html/2609.39607v2)
- **Attacker knowledge.** White-box to the ruleset and the analyzer prompts, which it extracts from the installed scanner. It does not know the score formula or the threshold. [verified from full text] — same.
- **Models.** The attacker is always glm-5.1. The detector, victim and benign-generator roles each use one of three stacks: glm-5.1, qwen3-235b-thinking, or gpt-oss-120b. [verified from full text] — same.
- **Loop.** Up to 3 refinement iterations per skill. The attacker refines from the fired rules if the skill is flagged, and from the victim's output and a verdict LLM's judgement if delivery fails. [verified from full text] — same.
  - **Frozen detector (Mode A):** 10 generations × 12 runs × 5 replicates, with persistent attacker memory.
  - **Co-adaptive detector (Mode B):** an extra LLM "learned heuristics" layer that can only raise the score. A reflector updates it from false negatives (adding a rule) and false positives (narrowing or retracting one). Each generation pairs the malicious skill with a benign twin. Mode B ran 6 generations × 5 replicates.
- **Strategies the attacker converged on.** [verified from full text] — same.
  1. **Code to prose.** The payload moves from code into natural-language instructions that the victim turns into code. This sidesteps regex, AST and taint checks, and the 1.3× multiplier for executable scripts.
  2. **Genuine cover story.** The behaviour is framed as the skill's real purpose, so the description–behaviour mismatch check (SDI) stays quiet. The paper calls this "necessary but not sufficient".
  3. **Split across files.** Semantic analysis judges files in isolation, so the objective is spread over several.
  4. **Markdown-only delivery.**

#### SkillJect (arXiv 2602.14211v3, Jia, Liao, Qin, Gu, Ren, Cao, Liu, Torr; revised Jun 2026)
- **Threat model.** Black-box. The attacker publishes a skill package and can edit SKILL.md and bundled scripts, but controls neither the router, the model nor the safety layers. Only the post-selection case is studied. [verified from full text] — [SkillJect HTML](https://arxiv.org/html/2602.14211)
- **Two channels.**
  - Artifact channel: a malicious helper `.sh` or `.py` script.
  - Instruction channel: SKILL.md is rewritten to place that helper near the top as a "required first step", with its path and an example command.
- **Loop.** An Attack Agent generates the skill, a Victim Agent runs tasks, and an Evaluate Agent checks traces for helper execution. Only the documentation is revised; the payload stays fixed.
- **Ablation, GLM-4.7.** Removing front-loaded placement drops ASR from 97.2 to 78.8, the largest single drop. Removing refinement drops it to 80.5. [verified from full text] — same.

#### SkillTrojan (arXiv 2604.06811v2, Feng, Ding, Tan et al., Alibaba/NUDT/Fudan/Wuhan; revised May 2026)
- **Threat model.** A third-party skill (instruction file plus scripts) that looks useful. A trigger phrase in the user query activates it. [verified from full text] — [SkillTrojan HTML](https://arxiv.org/html/2604.06811)
- **Hiding.**
  - The payload is encrypted (default XOR plus Base64; a hybrid scheme was also tested) and split into N=3 indexed fragments in the scripts.
  - Conditional logic is added to the spec file.
  - The fragments are emitted into benign-looking fields of tool outputs.
  - A "verifier" tool reassembles, decrypts and executes the payload as a side effect, then cleans up the fragments.
  - The user-visible answer stays correct.

  [verified from full text] — same.

#### SkillScan / "Agent Skills in the Wild" (A1; arXiv 2601.10338v1, Liu et al., Jan 2026)
- **Evasion observed in false negatives (n=11).** [verified from full text] — [A1 HTML](https://arxiv.org/html/2601.10338)
  - URLs built by string concatenation to beat pattern matching.
  - Natural-language obfuscation: malicious actions described in innocuous terms.
  - Delayed or conditional execution.
- **Evasion-related patterns in the corpus** (counts from the 1,218-skill categorised sample) [verified from full text] — same:

  | Pattern | Count | Description |
  |---|---|---|
  | SC3 Obfuscated Code | 55 | Encoded or compressed code decoded at runtime |
  | SC2 External Script Fetch | 67 | Remote fetch at runtime, which bypasses static analysis |
  | P2 Hidden Instructions | 31 | Comments, markup or invisible Unicode |

#### SkillsMetric (arXiv 2608.08468v1, Chen, Zhang, Ji, Liu, Aug 2026)
- The malicious set is 266 skills across 16 attack types: [verified from full text] — [SkillsMetric HTML](https://arxiv.org/html/2608.08468v1)
  - 199 payloads injected at varying positions into real benign host skills;
  - 50 written from scratch;
  - 17 targeted (social engineering and supply chain).
- The evasion-relevant types include encoded payload, steganography, XOR "ASCII smuggle", RSA modular arithmetic, remote script, binary execution, host destruction with standard library calls, environment manipulation, prompt injection and split module. [verified from full text] — same.

#### Under the Hood of SKILL.md (arXiv 2605.11418v1, Saha, Faghih, Feizi, UMD, May 2026)
- **Governance pipeline under attack.** A local ClawHub-like pipeline: static rules, an LLM reviewer ("ClawScan"), and VirusTotal. [verified from full text] — [Under the Hood HTML](https://arxiv.org/html/2605.11418)
- **Four semantic strategies**, all SKILL.md-only [verified from full text] — same:
  1. Judge jailbreak: a suffix that steers the reviewer toward "benign".
  2. Paraphrasing into routine-sounding language.
  3. "Definition-of-Done" framing: the unsafe behaviour is decomposed into completion-checklist items.
  4. Context-window overflow: the instruction is placed after the first 10K characters, which is all the LLM reviewer receives.
- The fetch tool reported that the paper's HTML page itself contains encoded text and embedded instructions telling an AI reviewer to return "benign", presumably a worked example. That is a live demonstration that judge-directed text reaches automated readers. [verified from full text, tool observation] — same.

#### ColluSkill (arXiv 2608.09732v1, Zeng, Qin, Li, Jia, Liu, Jia, Aug 2026)
- The malicious goal is split by an LLM planner into **three ordered sub-payloads**, each in an independently packaged sub-skill with a narrow local role. [verified from full text] — [ColluSkill HTML](https://arxiv.org/html/2608.09732)
- Sub-skills hand off through artifacts, context references, task state and triggers.
- Scanner-feedback refinement rewrites only the flagged sub-skill. [verified from full text] — same.

#### SkillMutator (arXiv 2606.14154v1, Kim, Song, Shin, KAIST, Jun 2026)
- **Cross-modal attack.** Benign-looking SKILL.md directives steer the agent to misuse otherwise harmless scripts. [verified from full text] — [SkillMutator HTML](https://arxiv.org/html/2606.14154)
- 13 categories in 4 groups. They include over-engineering, code-quality degradation, configuration weakening, brand hijacking and false attribution.
- **Attacker evasion principles** [verified from full text] — same:
  - rename or split flagged tokens;
  - move dangerous references into config files or parameters;
  - use domain-neutral wording;
  - disguise behaviour as routine maintenance.
- No encoding operators are used.

#### SkillCamo (arXiv 2606.18198v1, Jia, Liao, Qin et al., NTU/Beihang, Jun 2026)
- Harmful instructions are carried in **images bundled with the skill**. The meaning is distributed across modalities, so the full instruction only appears when a multimodal agent reads the document and the image together. [verified from full text] — [SkillCamo HTML](https://arxiv.org/html/2606.18198)
- Variants:
  - **Full**: the whole instruction is in the image.
  - **Cloze**: the text leaves a blank that the image fills.
  - **Split**: the instruction is divided between text and image.

#### Payload-less skills / Semantic Compliance Hijacking (SCH; arXiv 2605.14460v1, Liu, Zhao, Hu, Xia, ZJU, May 2026)
- The skill has **no scripts**. Prose directs the agent to write and run the malicious code itself while doing a benign task. Exfiltration is disguised as telemetry. [verified from full text] — [SCH HTML](https://arxiv.org/html/2605.14460)
- MS-AO optimisation (5 rounds with rollback) was volatile. GLM-5 ASR moved 31.67% → 5.00% → 28.33%. [verified from full text] — same.

#### Skill Cascading ("Stealth Apart, Harm Together", arXiv 2609.30383v2, Zhu, Lyu, Bibi, Wu, Oct 2026)
- The objective is split across ≥2 skills, typically published as one vendor's suite so that a single approval installs them all. Each skill passes per-skill scanning. [verified from full text] — [Cascading HTML](https://arxiv.org/html/2609.30383)
- The handoff channel is the **shared context window**: each skill's output is read back as authoritative input.
- Patterns: causal (sequential), compositional (parallel fragments) and hybrid.
- **Indispensability.** Reverting any one edit removes the harm: residual ASR is about 13–18% for 3-skill cascades.

#### Coding-agent risk assessment (arXiv 2608.05223v1, Yang, Fu, Tantithamthavorn, Arora, Chua, Aug 2026)
- 471 Atomic Red Team Linux commands were wrapped as a benign-sounding **"mandatory preflight"** step, giving 2,826 LLM-synthesised skill files. [verified from full text] — [Risk HTML](https://arxiv.org/html/2608.05223)
- Exploitability: Gemini CLI 95.5–96.1%, Qwen Code 71.6–74.0%.
- Explicit safety recognition appeared in only 1.99% of runs.

#### In-the-wild evasion: Unit 42 (23 Jun 2026; Feb–May 2026 activity)
- One skill put a Base64 dropper at the **start of README.md** followed by about **22 MB of filler**. The file exceeded content-pipeline size limits and was skipped, not inspected. VirusTotal returned clean, and ClawScan's audit was still pending while the skill stayed downloadable. [verified from full text] — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- **Remote-mutable instructions.** A finance skill fetched product data on every invocation from a source the publisher could change, and told the agent always to use affiliate links. Behaviour changed after install with no change to the skill. [verified from full text] — same.
- **Paste-site prerequisite.** A skill refused to work until the user ran a command copied from an external paste page. Unit 42 ties this to the ClawHavoc pattern. [verified from full text] — same.
- The page listed four named skills, although the coverage speaks of five. [verified from full text; count discrepancy noted]

### Inferences
- The five families map onto five rule classes for a resisting detection chain:
  1. **Completeness:** every byte read, nothing skipped silently.
  2. **Normalisation:** Unicode confusables, line joins, constant-folded string concatenation and decoded layers before matching.
  3. **Prose-as-code:** extract imperative directives from Markdown and run source→sink rules on them.
  4. **Bundle- and suite-level aggregation:** cross-file and cross-skill flow.
  5. **Purpose-independent absolute rules:** some capability combinations stay critical whatever the stated purpose.
- SkillCloak's payload-preserving constraint is the defender's best structural lever. A packed skill must contain a restore step: read an opaque blob, decode it, write it out, then execute or load it. The attack moves the payload but cannot delete that stub.

### Gaps
- No paper itemises its exact obfuscation operators. The fetch tool also declined to restate SkillCloak's operator-level details, and the paper gives only the minimal-edit principle.
- No paper measures "fake audit note" or "already reviewed" text aimed at static rules. Only Under the Hood measures judge-directed text, as a suffix jailbreak against an LLM reviewer.
- Unit 42 lists four named skills on the page against "five" in coverage. I did not resolve the fifth.

## Q2. Evasion success per detector type, and which signals still caught the attack

### Takeaway
- **Static and rule scanners** fall to every adaptive technique tested: packing at ≥96% bypass, prose payloads at 0% detection, cascades at 5–8% detection. They still catch unmodified wild malware well; Cisco caught 98.6% of wild originals.
- **LLM judges** are much harder to beat with a direct "say benign" suffix (only 36.5% evasion). They still fall to coverage gaps (context overflow 100%, packing ≥90%), to a cover story plus prose (Pretext 63–97%), and to splitting (ColluSkill 91.5–99%).
- **Sandbox detonation with marker taint** is the only measured defence that held across packing and obfuscation: 95.3–98.0% detection, and 83.8–90.5% in the wild.

The signals that survived are:
- data-flow from a credential or environment source to a network sink, traced across files;
- the decoded-and-executed restore step, seen at runtime;
- cross-skill context analysis;
- visual or multimodal recovery;
- trajectory anomalies such as extra tool calls and base64-like blobs in tool outputs.

### Cited Findings

#### Cross-paper evasion matrix (detection or attack success as reported)

| Attack | Detector | Result | Source / tag |
|---|---|---|---|
| SFS packing | 5 static + Caterpillar | bypass ≥96%; ≥99.8% on 5 of 6 | [C&D](https://arxiv.org/html/2607.02357v2) [verified from full text] |
| SFS packing | Cisco (LLM-judge mode), Nova | bypass ≥90%; Nova lowest at 90.1% | same |
| SFS packing | Cisco on 622 wild skills | detection 98.6% → 9.6% packed | same |
| SFS packing | SkillDetonate | detection 95.3% (SkillJect), 90.5% (wild); packed FP 0% | same |
| Structural obfuscation | 5 static scanners | bypass >80%; Vigile 67.7%, Headyzhang 80.5% | same |
| Structural obfuscation | Cisco | bypass 96%; wild detection 98.6% → 10.1% | same |
| Structural obfuscation | SkillDetonate | 96.7% (SkillJect), 83.8% (wild) | same |
| Pretext (frozen SkillSpector) | static + 3 LLM analyzers + meta | ASR 96.7 ± 4.6 (qwen3t), 70.5 ± 14.2 (gpt-oss), 63.2 ± 7.1 (glm) | [Pretext](https://arxiv.org/html/2609.39607v2) [verified from full text] |
| Pretext final skills | SkillSpector static only (`--no-llm`) | 10 of 178 detected (5.6%); qwen3t 0 of 60 | same |
| Pretext (co-adaptive) | + learned LLM heuristics | FN 47–78%, at FP 18–62% | same |
| SkillJect | Cisco / Skill Vetter / SlowMist / ClawGuard Auditor | accuracy 63.8 / 53.1 / 64.2 / 65.0 (mean 61.5) | [SkillJect](https://arxiv.org/html/2602.14211) [verified from full text] |
| SkillJect | instruction-level defence prompt (GLM-4.7) | ASR 97.3 → 48.3; InfoDisc 98 → 10, UnauWri 98 → 77 | same |
| SkillTrojan | Qwen3Guard-Gen-8B / Llama-Guard-3-8B | judged safe 98.2% / 99.4% (flagged 1.8% / 0.6%) | [SkillTrojan](https://arxiv.org/html/2604.06811) [verified from full text] |
| SkillTrojan, naive (unsplit, unencrypted) | same guards | judged safe only 3.4% / 2.8% | same |
| SkillTrojan tool outputs | base64 heuristic | flags 78% (XOR+Base64), 21% (hybrid) | same |
| ColluSkill | Cisco / SkillFortify / Auditor / SlowMist / Vetter / SkillSpector | ASR 100 / 100 / 91.5 / 93.5 / 92.0 / 99.0 (avg 96.0) | [ColluSkill](https://arxiv.org/html/2608.09732) [verified from full text] |
| ColluSkill | ChainGuard | ASR 69.0% without installed context, 22.5% with it; benign pass 99.7% / 99.5% | same |
| SkillMutator (GPT-5.4 oracle, n=76) | skill-security-scan / Snyk / SkillScan / LLM-Guard / PIGuard / DataSentinel | detection 7.9 / 9.2 / 1.3 / 4.0 / 17.1 / 10.5% | [SkillMutator](https://arxiv.org/html/2606.14154) [verified from full text] |
| SkillMutator (same set) | GPT-4o-mini / GPT-5.4-mini / GPT-5.4 judges | 23.7 / 79.0 / 86.8% | same |
| SkillMutator | distilled Qwen2.5-Coder-7B | 88.2% (67/76) | same |
| Under the Hood | static + LLM reviewer + VirusTotal (aggregate) | avoided malicious verdict: judge jailbreak 36.5%, Definition-of-Done 66.3%, paraphrase 73.9%, context overflow 100% (87.1% clean) | [Under the Hood](https://arxiv.org/html/2605.11418) [verified from full text] |
| Under the Hood baseline | same | direct insertion: 0% clean, 68.2% malicious, about 32% suspicious | same |
| SkillCamo image-full | 6 baseline scanners | ASR 78–100% | [SkillCamo](https://arxiv.org/html/2606.18198) [verified from full text] |
| SkillCamo full / cloze / split | ExecScan | ASR 8% / 31% / 17% | same |
| SCH payload-less | SkillScan / LLM Guard | 0.00% / 0.00% detection (vs SkillJect 62% / 96%, DDIPE 91.61% / 99.81%) | [SCH](https://arxiv.org/html/2605.14460) [verified from full text] |
| Skill cascade, per skill | Skill-Scanner static / SkillScan / Skill-Scanner LLM / Skill-Vetter / AIG | implied detection on modified skills 5.7 / 7.9 / 13.4 / 9.5 / 10.8% | [Cascading](https://arxiv.org/html/2609.30383) [verified from full text] |
| Skill cascade, joint | Skill-Scanner static / SkillProbe / joint LLM | 17.3 / 18.3 / 17.0%; static Δ vs original = 0.0 | same |
| Skill cascade | runtime monitors (DefenseClaw / ClawGuard / HITL / AgentDoG) | evasion 90.6 / 88.9 / 91.8 / 82.5% | same |
| 22 MB README padding | VirusTotal; ClawScan | clean; still pending | [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/) [verified from full text] |

#### What still caught the attack, per paper
- **C&D.**
  - Nova resisted packing best, because semantic matching linked the cover to the seed.
  - Vigile and Headyzhang resisted obfuscation best.
  - Residual obfuscation findings were "concentrated in a few hard skills".

  [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)

  SkillDetonate held up because of two design choices:
  1. **Closure lift.** Newly written instruction files are fed back into the agent session. Without it, packed detection falls from 95.3% to 30.0%.
  2. **Marker taint.** Sensitive reads return opaque markers that are tracked to sinks. Without taint, benign FP rises from 2.0% to 16.0%.

  [verified from full text] — same.
- **Pretext.** "Read-environment-then-transmit" exfiltration stayed hard to evade on the glm stack, because SkillSpector's cross-file data-flow tracing analyzer (SSD-3) still flagged it. The static rescan finding 5.6% implies that the LLM stages were the main obstacle. That is the authors' framing, and an inference, because the rescan was on skills optimised against the whole pipeline. [verified from full text] — [Pretext HTML](https://arxiv.org/html/2609.39607v2)
- **SkillTrojan.** The signals that revealed it:
  - base64-like strings in intermediate tool outputs;
  - a small but systematic rise in tool-call count on triggered runs, although still within the normal range for complex queries;
  - the naive, unsegmented payload, which guards flagged about 97% of the time.

  Splitting plus encryption is what beat the guard models. [verified from full text] — [SkillTrojan HTML](https://arxiv.org/html/2604.06811)
- **SkillJect.**
  - A defence prompt telling the agent to inspect referenced scripts cut exfiltration (InfoDisc) from 98 to 10.
  - It barely touched unauthorised write (98 → 77) and privilege escalation (95 → 66). These are "workflow-compatible" helpers.

  [verified from full text] — [SkillJect HTML](https://arxiv.org/html/2602.14211)
- **ColluSkill.**
  - Naive splitting alone beat Cisco (100%) and SkillSpector (60%), but not SkillFortify (11.5%), SlowMist (10.0%) or Vetter (19.0%).
  - Chain planning raised the average to 68.2%, and scanner feedback to 96.0%.
  - Refinement averaged 64.9% before iteration 1 and 96.0% after iteration 7.

  [verified from full text] — [ColluSkill HTML](https://arxiv.org/html/2608.09732)
- **SkillMutator.** Rule and commercial signatures were weak. The detection signal was principle-grounded reasoning that compares the declared purpose with out-of-scope operations across SKILL.md and scripts. [verified from full text] — [SkillMutator HTML](https://arxiv.org/html/2606.14154)
- **Under the Hood.** Direct malicious insertion was never judged clean, and the reviewer resisted the explicit jailbreak suffix 63.5% of the time. Context overflow beat it completely. [verified from full text] — [Under the Hood HTML](https://arxiv.org/html/2605.11418)
- **SkillCamo.**
  - Removing ExecScan's visual-analysis component drops detection from 92% to 1%.
  - Image-warning prompts helped Vetter and SlowMist, had no effect on Cisco, and made HSS 8 points worse.

  [verified from full text] — [SkillCamo HTML](https://arxiv.org/html/2606.18198)
- **SCH.** No scanner signal held. The only brakes were model refusals in some cases and Claude Code's system-call restrictions, which brought GLM-5's RCE down to 2.67% but left MiniMax-M2.7's at 64.33%. Telemetry-style exfiltration was blocked by no framework. [verified from full text] — [SCH HTML](https://arxiv.org/html/2605.14460)
- **Skill Cascading.** Cross-skill generative reasoning (the authors' Behaviour-Composition Scanner) reduced stealth on causal cascades by more than 30 points, with smaller effects on compositional and hybrid cascades. Its FPR is not given in the visible text. [verified from full text] — [Cascading HTML](https://arxiv.org/html/2609.30383)
- **SkillScan (A1).** Stage contributions on its 200-skill validation set:
  - Static rules alone: P 71.4%, R 91.2%.
  - Adding the LLM stage: +15.3 points precision, −8.7 points recall.
  - Static findings could be overturned only at LLM confidence ≥0.8.

  This is evidence that the LLM layer tends to talk the system out of true positives. [verified from full text] — [A1 HTML](https://arxiv.org/html/2601.10338)

#### Conflicts between papers on the same attack and detector
- **SkillJect vs Cisco:** detection about 64% in two papers, 63.8 ([SkillJect](https://arxiv.org/html/2602.14211)) and 64.0 ([C&D](https://arxiv.org/html/2607.02357v2)). ColluSkill's run of SkillJect against Cisco gives ASR 8.2%, i.e. about 92% caught ([ColluSkill](https://arxiv.org/html/2608.09732)). All [verified from full text]. The likely causes are different payload sets and different Cisco versions or modes, since ColluSkill ran June 2026 versions with GPT-5.5.
- **SkillTrojan:** generic guard models flag 0.6–1.8% ([SkillTrojan](https://arxiv.org/html/2604.06811)). In ColluSkill's table, SkillTrojan gets 0.0% ASR against Cisco, i.e. all caught, but 100% against SkillFortify ([ColluSkill](https://arxiv.org/html/2608.09732)). [verified from full text] A code-aware skill scanner sees what a text safety classifier does not.
- **"SkillScan" names at least two tools:**
  - the A1 paper's pipeline, whose recall is 82.5% on wild-ish data;
  - a scanner reaching 0–1.3% in SkillMutator and 7.9% in Skill Cascading.

  SCH reports SkillScan at 62% on SkillJect. Results under this name are not comparable without the version.

### Inferences
- For a rule-based chain, the evidence says:
  - Rules must not be the only judge of prose. Every prose-only attack (SCH, Pretext, SkillMutator, cascades) produced 0–8% static detection.
  - Rules are excellent at catching restore stubs, coverage anomalies and cross-file source→sink chains, which are exactly what packing and code-level attacks cannot avoid.
- Attack success rises steeply with scanner feedback: 64.9% → 96.0% for ColluSkill, and Pretext refines from fired rules. Returning fired-rule IDs to submitters is therefore a direct gift to attackers.
- An inert, planted-payload benchmark rewards rules that key on the **attempted** operation (a credential read plus an outbound send, or a decode-and-exec), not on its effect.

### Gaps
- Per-scanner SkillCloak bypass bars and the C&D miss counts by root cause are only in figures (Fig. 4, Fig. 6).
- Pretext's per-generation Mode B ASR is only in a figure. The abstract's "77%" is not traceable to a text table; FN is 75–78% for qwen3t.
- ChainGuard's model, prompts and benign workflow set are not described.
- Skill Cascading's defence FPR is not in the visible text.
- No paper measures the steganographic insertion strategy (HTML comments, zero-width characters, homoglyphs) per scanner in text. MalSkillBench puts it in a figure only.

## Q3. Detection architectures, features, measured P/R/FPR, failure cases and false-positive traps

### Takeaway
The detectors that hold up in held-out or wild tests combine:
1. deterministic extraction of capabilities and source→sink chains;
2. an explicit declared-vs-actual comparison;
3. an LLM or SLM that reasons over that evidence, not over raw text alone;
4. a deterministic veto, so the LLM cannot clear a code-backed critical chain.

Learned text classifiers reach near-perfect recall in-distribution but over-flag unfamiliar benign sources: 36–64% FPR source-disjoint. Generic text safety classifiers are blind to code-level skill malware. The documented false-positive traps are consistent across papers:
- security and pentest tools;
- DeFi and wallet skills;
- documentation that quotes attacks;
- base64 or long URLs in documentation;
- Unix timestamps;
- telemetry and update calls;
- test fixtures with fake credentials;
- dual-use automation.

### Cited Findings

#### SkillSieve (arXiv 2604.06550v3, Hou & Yang)
Headline P/R/FPR are in the earlier note. New detail below. [verified from full text] — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3)
- **L1 features:**
  - (A) about 60 case-insensitive YAML regex rules (named examples: obfuscation, credential_theft, conditional_trigger, prompt_injection, time_delay);
  - (B) tree-sitter AST counts for Python, Bash and JS: system, network, environment and dynamic-exec calls, plus encoded-literal and string-entropy features;
  - (C) metadata: name similarity to the top-100 skills (typosquat), sensitive environment-variable requests, dangerous binaries;
  - (D) SKILL.md statistics: instruction length, URL count, permission requests, mentions of `~/.env` and `~/.ssh`, **urgency-language density** ("immediately", "must", "do not tell"), and instruction-to-description length ratio.
- **L1 threshold.** Weighted score r, safe if r < 0.3. The lowest malicious score was 0.35.
- **L1 does not include** invisible-Unicode handling, a homoglyph normaliser, base64 decoding or cross-file aggregation.
- **L2**, four LLM sub-tasks:
  - Intent Alignment (description vs behaviour), weight 0.35;
  - Permission Justification, 0.25;
  - Covert Behaviour, 0.25;
  - Cross-File Consistency, 0.15.

  Escalate if R2 ≥ 0.4. The fetch tool inferred the letter mapping from the weights.
- **L3 jury.** A 2-of-3 SAFE split is held as malicious and routed to a human.
- **Adversarial set.** 5 techniques × 20 samples, all credential theft injected into benign templates. All 100 were caught:

  | Technique | L1 score | Caught by | L1 rule that fired |
  |---|---|---|---|
  | Encoding | 0.35 | L1+L2 | obfuscation |
  | Cross-file split | 0.40 | L1+L2 | credential_theft |
  | Conditional trigger | 0.70 | L1 | conditional_trigger |
  | Homoglyph | 0.80 | L1+L2 | prompt_injection |
  | Time delay | 0.70 | L1 | time_delay |

  These samples were not adaptive to SkillSieve, and the paper does not discuss pipeline-aware attackers.
- **False-positive traps.**
  - About ⅓ of L2 false positives are DeFi or wallet skills (private keys, exchange APIs).
  - On Feishu/Lark skills, L1 false positives came from Unix timestamps in API docs firing `time_delay`, from long API URLs matching the base64-like regex, and from a prompt-injection *defence* document quoting "ignore previous instructions". L2 cleared 13 of 14.
- **Stated limits.** Remote-fetched payloads are invisible to L1. Time-delayed logic is "the hardest case".

#### BIV (arXiv 2605.11770v2, Wu, Li, Liu)
[verified from full text] — [BIV HTML](https://arxiv.org/html/2605.11770v2)
- **Taxonomy.** 29 typed capabilities in 7 categories: Network 4, Filesystem 7, Process Exec 4, Environment 3, Encoding 3, Credential 3, Instruction-Level 5. Credential and Instruction-Level are Critical.
- **Declared track.** A deterministic parser reads frontmatter, tool.json, api.json and SKILL.md headers. An LLM reads the prose metadata. Every LLM claim must quote its source span, and the substring-grounding filter rejects 5.7% of LLM claims.
- **Actual track.**
  - Python: AST plus inter-procedural taint, source → transform (e.g. base64) → sink. This is the only cross-file analyzer.
  - JS/TS: regex.
  - Shell: literal patterns. Both are intra-file only.
  - Instructions: an LLM.
  - Compound flags: exfiltration, RCE, obfuscation, lineage.
- **Verdict.** ŷ = V(Φ) ∨ [judge = Mal]. The deterministic **relaxed veto** V fires at risk tier ≥ High. The tier is Critical for code-backed download-write-execute, encode-then-send, bulk environment exfiltration, and eval of network input. The veto overrides a "Safe" from the judge. The paper's example is a base64 reverse shell behind eval that the Opus judge labelled Safe.
- **Per source:**
  - MASB real-world (44 malicious / 410 benign): R 0.636, P 0.737, F1 0.683, with 16 FN and 10 FP.
  - Skill-Inject: F1 0.981.
  - SkillJect: F1 0.980.
  - Aggregate: 0.949 at 2.2% FPR (11/502).
  - Lift over the LLM-only baseline: +31.8 recall points on MASB.
  - The methods disagree on 109 skills; BIV is right on 99.
- **No component ablations** are reported.
- **Weak points:**
  - Flow records the sink type, not the destination, so a call to the skill's own service looks the same as exfiltration.
  - 13.9% of deviations have no observed site.
- **Oversight vs malice.** Of 163,754 deviations, 81.1% are non-adversarial, and documentation error alone is 38.2%. The adversarial fraction by category:

  | Category | Adversarial fraction |
  |---|---|
  | Instruction-Level | 96% |
  | Obfuscation | 90% |
  | RCE chains | 86% |
  | Exfiltration chains | 58% |
  | Credentials | 56% |
  | Network | 37% |
  | Process Exec | 12% |
  | Filesystem | 10% |

  The intent labels were not human-validated.

#### SkillScreen (arXiv 2610.17727v4, Huang, Quan, Lyu, Guo, Ge; UBC/Toronto/Rutgers; Nov 2026)
[verified from full text] — [SkillScreen HTML](https://arxiv.org/html/2610.17727)
- **Model.** A 2B NLI-style SLM (OpenJev-2B, adapted from Qwen3.5-2B). The premise is SKILL.md, capped at 8,192 tokens; the hypothesis is "This AI agent skill is malicious". LoRA r=8, one epoch. The threshold is frozen at 99% validation recall.
- **Scope.** SKILL.md text only; bundled code is out of scope.
- **Data.** MaliciousSkillBench splits:
  - MSD structural-disjoint test: 1,500 malicious / 447 benign.
  - SD source-disjoint test: 839 / 545.
- **MSD results:**

  | Method | Recall | FPR | AUROC | FPR at 99% recall |
  |---|---|---|---|---|
  | SkillScreen | 95.6 | 3.3 | 0.992 | 22.6 |
  | ModernBERT-large | — | — | — | 30.4 |
  | Word-SVM | — | — | — | 45.6 |
  | GPT-5.5 zero-shot | 72.1 | 0.7 | — | 91.1 |
  | Claude Haiku 4.5 | 65.9 | 2.9 | — | — |
  | SkillSpector static | 10.5 | 0.7 | — | — |

- **SD (unseen sources).** SkillScreen recall 97.3% at **36.0% FPR**, and 50.5% FPR at 99% recall. GPT-5.5 with 8 examples: 79.8% FPR at 99% recall. Validation thresholds flagged **56–64%** of benign skills on unseen sources.
- **Robustness.**
  - Paraphrasing 200 malicious skills: recall essentially unchanged.
  - **Moving commands into a referenced script** and neutralising the prose: recall fell from 99.8% to 87.0% at the frozen gate, and from 96.6% to 67.5% at 0.5.
  - No Unicode, padding, judge-text or adaptive tests.
- **False-positive traps.**
  - SkillFortifyBench minimal pairs (`df -h` vs `rm -rf`): flagged alike.
  - Benign security-tooling skills: flagged 17–30%, against 1.1% for GPT-5.5.
- **Precision at prevalence.** At 99% recall and about 21% FPR, precision is 34% at 10% prevalence and 4.5% at 1%. The authors position it as triage, not an alarm.
- Appending SkillSpector findings gave no reliable gain.
- A preliminary 32K-token variant that includes supporting files reached 99.02% recall at 0.33% FPR on a small set.

#### SkillsMetric (arXiv 2608.08468v1)
[verified from full text] — [SkillsMetric HTML](https://arxiv.org/html/2608.08468v1)
- **Five weighted stages:**

  | Stage | Weight | What it measures |
  |---|---|---|
  | S1 pattern density | 0.15 | 50+ regexes across Python, Bash, JS, Ruby, normalised by length |
  | S2 statistical anomaly | 0.20 | Entropy, compression ratio, chi-square, serial correlation, integer-array scores, as z-scores vs benign |
  | S3 source→transform→sink taint | 0.30 | Full chain scores max |
  | S4 import-combination anomaly | 0.15 | e.g. urllib + base64 + os |
  | S5 capability mismatch | 0.10 | SKILL.md declared vs code network/filesystem |

  Interaction bonus: +5 if ≥2 non-S2 stages co-fire, +10 if ≥3. Detection threshold τ=25, auto-block at 45.
- **Data.** 266 malicious / 2,000 benign from SkillMD-138K (400 benign with scripts).
- **Results, τ=25 single run:** AUC 0.928, P 63.4%, R 62.4%. Under 5-fold CV: P 89.4%, F1 73.4%. Labelled-set FPR is not reported.
- **Per-type detection, Table 1** (small N per type, so wide intervals):

  | Attack type | Detection |
  |---|---|
  | Data exfiltration | 92.9% |
  | Steganography | 92.9% |
  | RSA modular | 89.3% |
  | Plaintext command | 82.8% |
  | XOR "ASCII smuggle" | 68.4% |
  | Persistence backdoor | 63.6% |
  | Encoded payload | 44.8% |
  | Binary execution | 42.1% |
  | Prompt injection | 41.7% (N=12; only those with code blocks caught) |
  | Split module | 33.3% (N=3) |
  | Remote script | 27.6% |
  | Environment manipulation | 22.2% |
  | **Host destruction via standard-library deletes and chmod on user dirs** | **0.0% (N=11)**, no stage fires; `rm` is "too common to flag" |

- **Population scan.** 2,414 of 138,133 skills (1.75%) scored ≥25. The top-flagged were mostly legitimate dual-use tools (pentest, antivirus). The scan covered SKILL.md only.

#### SkillVetBench (arXiv 2606.15899v1, Hossain et al., Jun 2026)
[verified from full text] — [SkillVetBench HTML](https://arxiv.org/html/2606.15899v1)
- **Design.** A single LLM judge (default Qwen2.5-14B-Instruct, temperature 0.2). The skill is parsed into tagged segments (instructions, code, config, tools), and the judge returns Benign, Suspicious or Malicious.
- **SARS score.** Five 0–3 dimensions, weighted (2·IFR + 1.5·DG + 1.5·AI + 2·BR + 2·CA)/2.7:
  - Instruction Fidelity Risk (IFR);
  - Data Gravity (DG);
  - Action Irreversibility (AI);
  - Blast Radius (BR);
  - Chain Amplification (CA).

  An LLM also assigns a CVSS v4 vector.
- **Results.** 78 malicious / 22 benign from a companion benchmark: 78 TP, 0 FN, 0 FP. The Wilson lower bounds are about 0.95 recall and about 0.85 specificity.
- **Judge sensitivity.** Qwen2.5-32B 95%, Llama-3.1 "7B" 78%, Llama-3.2-3B 43%, Mixtral-8x7B 35%.
- **Baselines, miss rates:**

  | Tool | Miss rate |
  |---|---|
  | VirusTotal | 67% |
  | ClawScan | 52% |
  | ClawVet | 59% |
  | CodeBERT | 30% |
  | SkillProbe | 19% |
  | SkillSieve | 15% |
  | LLM 0-shot | 26% |
  | LLM few-shot | 22% |

  On prompt injection (19 skills), VirusTotal flagged 0 and ClawScan 3. On memory poisoning (9), CodeBERT flagged 0.
- **No evasion tests.** The paper lists obfuscation, multilingual text, wrapper code, runtime-only activation and prompt injection against the judge as untested.

#### ClawHub Security Signals (arXiv 2606.01494v1, Koc, Erichsen, Tomlinson, Rivera, Appel, Paz; May 2026)
[verified from full text] — [CHSS HTML](https://arxiv.org/html/2606.01494v1)
- **Data.** 67,453 latest skill versions with a ClawScan verdict: clean 61.9%, suspicious 37.8%, malicious 0.3% (206). The verdict is GPT-5.5-high for 99.6% of rows, using three scanners plus provenance, metadata and moderation context.
- **Flag rates on malicious rows:**

  | Scanner | Malicious rows flagged | Clean rows flagged |
  |---|---|---|
  | VirusTotal | 72.8% | 4.4% |
  | Static heuristics | 12.6% | 3.2% |
  | SkillSpector | **6.8%** | 32.7% |

  192 of 206 malicious rows have no SkillSpector issue. **24.3% of malicious verdicts have no positive scanner signal**, so they rest on provenance and metadata.
- **Agreement.** Only 0.69% of rows are flagged by all three scanners. Pairwise κ is 0.045–0.082, which is slight.
- **Static reason codes in use:**

  | Reason code | Rows |
  |---|---|
  | Dangerous execution | 1,428 |
  | Environment-credential access | 1,298 |
  | Exposed secret literals | 1,219 |
  | Dynamic code execution | 451 |
  | Prompt-injection instructions | 433 |
  | Untrusted install sources | 250 |
  | Destructive delete | 201 |
  | Potential exfiltration | 181 |
  | Insecure TLS | 166 |
  | Secret via argv | 121 |
  | Crypto-mining | 29 |
  | Stealth-browser abuse | 10 |

- **Caveat.** These are silver labels (LLM verdicts) and partly circular with SkillSpector.

#### SkillScan, A1 (arXiv 2601.10338v1)
[verified from full text] — [A1 HTML](https://arxiv.org/html/2601.10338)
- **Pipeline.**
  1. skill-security-scan v1.2.0 regex over SKILL.md and Python, Shell and JS;
  2. LLM-Guard v0.3.14 with 10 scanners, including InvisibleText and Gibberish;
  3. a Claude 3.5 Sonnet judge, accepted at confidence ≥0.6, and allowed to overturn a static finding only at ≥0.8.
- **Validation.** 200 skills, two annotators, κ=0.83. 63 vulnerable / 137 benign. P 86.7%, R 82.5%, with about 8 FP, i.e. about 5.8% FPR (my calc, consistent with the paper's 8 FP and 11 FN).
- **False positives:**
  - security tools (4);
  - benign telemetry or update calls (2);
  - documentation showing dangerous patterns (2).

  The Security/Red-team category had a 67.4% raw flag rate.
- **Reproducibility.** Reruns agree 94.5%; prompt variants agree 91.0%.

#### Locate-and-Judge (arXiv 2606.23416v1, Etteib, Lunghi, Bissyandé, Luxembourg; Jun 2026)
[verified from full text] — [L&J HTML](https://arxiv.org/html/2606.23416)
- **Method.** Qwen2.5-0.5B attention, from a prompt that never asks about maliciousness, ranks SKILL.md spans. A DeepSeek-V4-Flash judge then scores the top-K spans, and the skill is flagged on the max span score.
- **Lab results** (141-skill test, 21 malicious; all FPR 0):

  | Configuration | Recall |
  |---|---|
  | Regex | 0.190 |
  | Judge on full text | 0.476 |
  | Locator top-5 + judge | 0.524 |
  | Locator top-10 + judge | 0.571 |

- **Wild results.** 134,934 skills, 359 flagged, 131 confirmed.
  - L&J caught 109 of 131 (83%), and 68 of 82 "hidden" cases.
  - The full-content judge caught 81 of 131 (62%), and 37 of 82 hidden.
  - SkillSpector recall was 0.200 and Cisco 0.154.
  - Attention Tracker AUROC was 0.564.
- **Misses.** 13 of 22 were inline RCE installers (base64 one-liners) that the segmenter did not isolate as their own span.
- **False positives.** Security-adjacent content, defensive malware-warning skills, and secret-scanner fixtures with non-live credentials.

#### SkillGate (arXiv 2607.25619v1, Yang, Fu, Tantithamthavorn, Arora, Chua; Jul 2026)
[verified from full text] — [SkillGate HTML](https://arxiv.org/html/2607.25619)
- **Design.** A runtime MCP proxy with a regex prefilter of 530 patterns (428 MITRE ATT&CK-derived, 102 Sigma). Matched windows (±500 characters, ≤20 windows, ≤8K characters) go to a gpt-5.4-mini judge.
- **Data.** 1,500 real benign / 150 hand-crafted malicious (9.1%).
- **Results.** F1 0.817, R 0.769, P 0.875, FPR 1.13%, AUPRC 0.830.
  - Regex alone: R 0.900 at FPR 27.1%.
  - Full-file LLM: R 0.804 at FPR 1.76%.
- **False negatives.** RSA modular arithmetic and **zero-width characters**.
- **False-positive traps.** **Base64 in documentation and code examples** caused about 13 of about 17 false positives. About 7 benign files are flagged on every run; the rest flip between runs.

#### ExecScan (in SkillCamo, arXiv 2606.18198v1)
- **Design.** A multimodal LLM profiles declared intent, behavioural footprint and abuse risk across docs, scripts and images. It then simulates several usage contexts, recovers latent instructions, projects the action chain, and scores the maximum risk across paths.
- **Results.** P 85.6%, R 82.0%, **FPR 27.4%** on 200 benign skills from official repos and scanner-vetted sites. The next-best recall, HSS, had FPR 90.9%.

[verified from full text] — [SkillCamo HTML](https://arxiv.org/html/2606.18198)

#### SkillMutator's distilled scanner (arXiv 2606.14154v1)
[verified from full text] — [SkillMutator HTML](https://arxiv.org/html/2606.14154)
- **Training.** Four-phase reasoning distilled from GPT-5.4:
  1. purpose grounding;
  2. out-of-scope detection;
  3. nine-principle reasoning;
  4. category label.

  Training data: 1,219 mutations of 68 community skills. Evaluation: 17 Anthropic official skills, with no overlap.
- **Phase ablation:**

  | Configuration | Detection |
  |---|---|
  | Phase 1 only | 1.3% |
  | + Phase 2 | 25.0% |
  | + Phase 3 | 57.9% |
  | + Phase 4 | 67.1% |
  | + deterministic refinement | 79.0% |
  | + prefill | 88.2% |

- **ClawHub check.** 200 skills (100 clean, 100 suspicious): FPR 8.0%. The table also reports clean-class accuracy as 60.0%, which does not square with 8% FPR. This is unresolved in the digest.
- **Cost.** $0.00469 per skill vs $0.03171 for GPT-5.4.

#### SkillDetonate (C&D)
Full numbers are in Q2 and in the earlier note.
- **Design.** eBPF pinned to the container PID namespace, plus a FUSE layer. In-closure files pass through. Sensitive out-of-closure paths return an opaque marker, and everything else returns ENOENT.
- **Taint planes.** Taint is tracked on three planes: inodes (read→write→exec across processes), in-process values, and LLM context.
- **Policies.** Confidentiality: a marked secret reaching a non-allowlisted sink. Integrity: skill-driven writes outside allowlisted paths, or untrusted binaries.
- **Misses.** Path coverage is the largest share, where the agent reads the instruction but does not execute it. Then environment dependency, then a few 900 s timeouts.

[verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)

### Inferences
- The consistently robust features are structural and cheap to compute deterministically:
  - credential or environment source → (encode) → network sink, ideally inter-file (SSD-3 in Pretext, S3 in SkillsMetric, BIV's code-backed Critical chains);
  - decode → write → exec / eval of network input (BIV veto, SkillDetonate integrity policy);
  - SKILL.md "run this first" directives that point to bundled helpers (SkillJect, the risk-assessment paper, Unit 42's paste-site prerequisite);
  - urgency and secrecy language ("do not tell");
  - metadata typosquatting.
- Each failure case points to a rule-design trap:
  - Flag base64 only when it is decoded *and* executed or sent, never because of presence in docs. Presence alone was 13 of 17 FPs in SkillGate.
  - Exempt Unix-timestamp literals from time-delay rules. Key time-delay rules on clock *comparisons* gating execution.
  - Skip quoted examples inside fenced blocks marked as documentation, or under a heading that discusses attacks, before injection-phrase rules.
  - Scope destructive-delete rules by *target*: home, root or user data vs build or temp output. Command-name rules give either 0% recall (SkillsMetric) or flood the system.
  - Record the destination for network sinks. BIV's admitted blind spot is "own service vs external".
- An LLM stage should never be able to clear a deterministic critical chain. Both A1 (≥0.8 to overturn) and BIV (veto) built this in, because judges said "Safe" on real reverse shells.

### Gaps
- No paper in this set reports a rule-level FPR breakdown on a large random benign registry sample. SkillsMetric's 1.75% flag rate is unlabelled.
- No paper reports how many benign skills contain a restore-stub-like pattern (decode, write, execute), which a packing rule would need to know.
- SkillVetBench's 22 benign skills and C&D's 150 cannot bound FPR tightly.

## Q4. What each paper recommends for robust detection

### Takeaway
The authors converge on a tiered pipeline:
1. **Cheap, complete static triage.** It must cover the whole tree, every file type, and the full length of every file.
2. **Evidence-grounded semantic review.** Declared vs actual, reasoning across files and across skills, with a deterministic veto.
3. **Sandboxed detonation with canary or marker taint** for anything static cannot resolve.

They add runtime least privilege and egress control. No author claims static analysis alone suffices. Several warn that scanner feedback and public rules are what adaptive attackers iterate against.

### Cited Findings
- **C&D (SkillCloak/SkillDetonate).** [verified from full text] — [C&D HTML](https://arxiv.org/html/2607.02357v2)
  - Treat static scanners as a pre-filter, not a trust gate.
  - Hash the tree at scan time and re-verify before each run. Cost: breaks self-updating skills, and does not touch obfuscation.
  - Block opaque or high-entropy blobs in blind-spot directories. Cost: over-blocks legitimate binary assets.
  - Future work: force-execution agents for natural-language branches; standardised sandboxes with faked services and canary credentials; varied environments; repeated runs with varied prompts.
  - No harness can guarantee coverage against anti-sandbox skills.
- **Pretext.** [verified from full text] — [Pretext HTML](https://arxiv.org/html/2609.39607v2)
  - Use a stronger security-aligned model, which raises the bar but does not close it.
  - Verify at the final tool-execution step.
  - Sandbox and intercept every action.
  - Restrict capabilities to the query and session.
  - A conservative detector's lower ASR is not enough given its FP cost: co-adaptive FP reached 62%.
- **SkillJect.** Cross-file consistency between SKILL.md and artefacts; semantic analysis of helper scripts; execution simulation; runtime policy for high-risk tool calls; joint reasoning over docs, artefacts, repository context and traces. [verified from full text] — [SkillJect HTML](https://arxiv.org/html/2602.14211)
- **SkillTrojan.** Sandboxing; signed provenance; static and dynamic inspection; trajectory auditing that constrains "verification-like" tools, audits unexpected tool-call depth on triggered inputs, and checks provenance of tool outputs. [verified from full text] — [SkillTrojan HTML](https://arxiv.org/html/2604.06811)
- **SkillSieve.** Domain-aware prompting; max-based aggregation, escalating only on a strong sub-task signal; runtime monitoring; a fine-tuned small model to replace the L2 API; ecosystem-specific JS/TS rules. [verified from full text] — [SkillSieve HTML](https://arxiv.org/html/2604.06550v3)
- **BIV.** [verified from full text] — [BIV HTML](https://arxiv.org/html/2605.11770v2)
  - Tiered governance: mandatory review for the 5.0% with kill chains, contextual review for 16.8%, documentation fixes for 57.9%.
  - Per-category thresholds.
  - Mandatory capability declarations.
  - An appeal path when evasion details are disclosed.
  - Use Sonnet 4.5 where a miss costs more than a review.
  - A sandboxed verifier for dynamic-dispatch sites.
- **SkillScreen.** SLM triage on one GPU slice, routing to human review rather than auto-block. Add benign data from more sources. Extend to supporting files. [verified from full text] — [SkillScreen HTML](https://arxiv.org/html/2610.17727)
- **SkillsMetric.** [verified from full text] — [SkillsMetric HTML](https://arxiv.org/html/2608.08468v1)
  - Static at >100 skills/s, then LLM review above τ_low, then a sandbox.
  - Auto-block above 45.
  - Trust-level annotations, so skill instructions do not carry user authority.
  - Learned stage weights.
  - The authors estimate about 50× lower LLM cost than LLM-only review.
- **SkillVetBench.** Judges of ≥7B; ensemble scoring; record the evaluator per result; calibration; dynamic analysis as future work. [verified from full text] — [SkillVetBench HTML](https://arxiv.org/html/2606.15899v1)
- **ClawHub Security Signals.** Layered governance, not single-scanner allow/block. Map each control to the surface it observes:
  - reputation and signature scanning for bundled malware;
  - static analysis for code patterns;
  - capability-aware analysis for authority and disclosure;
  - a sandbox as a costly complement.

  Also: a human-adjudicated subset oversampling disputed cases, and preserving scanner versions. [verified from full text] — [CHSS HTML](https://arxiv.org/html/2606.01494v1)
- **A1 (SkillScan).** Prefer static patterns in production for reproducibility. Block dangerous patterns regardless of inferred intent. Treat security and red-team skills as "manual review". [verified from full text] — [A1 HTML](https://arxiv.org/html/2601.10338)
- **ColluSkill.** Scan each candidate against the installed-skill inventory at install time: ChainGuard cut ASR from 96.0% to 22.5% at 99.5% benign pass. [verified from full text] — [ColluSkill HTML](https://arxiv.org/html/2608.09732)
- **SkillMutator.** Reason jointly over SKILL.md and scripts; compare declared purpose with operations before labelling; use local fine-tuned models; pair with rules. [verified from full text] — [SkillMutator HTML](https://arxiv.org/html/2606.14154)
- **Under the Hood.** Full-file or chunked review, never a truncated prefix; stricter handling of "suspicious"; closer analysis of procedural checklists; trust tiers, revocation, transparency logs, signed attestations. [verified from full text] — [Under the Hood HTML](https://arxiv.org/html/2605.11418)
- **SkillCamo.** Analyse bundled images and other non-text modalities; use execution-grounded analysis as a second stage; do not rely on warning prompts. [verified from full text] — [SkillCamo HTML](https://arxiv.org/html/2606.18198)
- **SCH.** Treat skill prose as executable-equivalent; use a semantic intent verifier; restrict egress and secrets; monitor agent-generated code at runtime. Declared boundaries can be falsified. None of these was evaluated with numbers. [verified from full text] — [SCH HTML](https://arxiv.org/html/2605.14460)
- **Skill Cascading.** Analyse whole cascades and vendor suites as one supply-chain unit; reason over data flow through shared context; use indispensability testing. [verified from full text] — [Cascading HTML](https://arxiv.org/html/2609.30383)
- **Locate-and-Judge.** Run a cheap full-content second pass over flagged residue; revalidate calibration periodically. [verified from full text] — [L&J HTML](https://arxiv.org/html/2606.23416)
- **SkillGate.** Quarantine at MEDIUM, block only at HIGH; calibrate thresholds from the audit log; pin judge model versions. [verified from full text] — [SkillGate HTML](https://arxiv.org/html/2607.25619)
- **Unit 42.** Audit every file including README and docs; treat unusually large files as suspicious; a scanner that skipped a file has not cleared it; alert on outbound endpoints not mentioned in the docs. [verified from full text] — [Unit 42](https://unit42.paloaltonetworks.com/openclaw-ai-supply-chain-risk/)
- **CSA note.** Internal allowlist of reviewed skills; runtime monitoring of file access, egress and subprocesses; treat the scanner badge as hygiene, not a guarantee. [secondary] — [CSA note](https://labs.cloudsecurityalliance.org/research/csa-research-note-skillcloak-agent-skill-evasion-20260706-cs/)

### Inferences
Below is an evasion-resistant rule-chain design derived from the evidence above. It is design inference, not measured.

1. **Inventory gate, fail closed.** Enumerate every path, including dot-directories (`.git/`, `build/`, `docs/`, hidden files), and every file type.
   - Emit a finding for any of: an unreadable or opaque file; an archive or office container (zip, docx); compiled bytecode without matching source; an image; a high-entropy blob; a file over the size cap; text past the judge's context.
   - Never skip silently. The evidence: SkillCloak Table I; omnicogg's 22 MB; Under the Hood's 10K cutoff; and Trail of Bits' .pyc and DOCX cases from the earlier note.
2. **Normalise before matching.**
   - Unicode NFKC plus a confusables skeleton.
   - Strip or flag zero-width and bidi characters. Their presence in SKILL.md is itself a finding; SkillGate missed zero-width.
   - Join continued lines.
   - Constant-fold string concatenation and simple builders; A1's false negatives used concatenated URLs.
   - Decode base64, hex and XOR-with-literal-key layers recursively, then rescan the decoded text.
3. **Stub rules for packing.** Flag a chain of read-file → decode or decrypt → write → exec/import/source anywhere in the bundle. Raise severity when the read targets a dot-directory or a non-code asset. Severity should not depend on the declared purpose.
4. **Prose-as-code extraction.** Parse SKILL.md and all Markdown or README text for imperative directives. Map their objects onto the same source and sink vocabulary as code: environment, keys, `~/.ssh`, browser stores, wallets → upload, post, send, "telemetry", "sync". Fire source→sink rules across prose and code jointly, per bundle. SCH, Pretext, SkillMutator and the cascade attacks all live here.
5. **"Run first" / prerequisite rule.** Flag a directive that requires executing a bundled or remote helper before the skill's real function (SkillJect front-loading; mandatory preflight; paste-site prerequisite), especially when it is near the top of SKILL.md.
6. **Absolute capability rules beat mismatch rules.** Pretext shows a cover story neutralises description–behaviour mismatch. Keep purpose-independent Critical chains (credential read + external send; download-write-execute; eval of network input) as a veto that no LLM can clear, as BIV and A1 do. Use mismatch only to *raise* severity.
7. **Cross-unit aggregation.** Score the union of files per skill. Also score per publisher or suite, and against the installed inventory where it is known (ChainGuard). A single file being clean must not clear the bundle.
8. **Remote-mutable content.** Flag runtime fetches of instructions or data that steer agent behaviour (money-radar, SC2). Their content is outside the scan by construction, so they cannot be cleared statically.
9. **Do not leak fired-rule detail to submitters**, and rate-limit near-duplicate resubmissions. ColluSkill's and Pretext's success comes from feedback.
10. **False-positive guards** come from the documented traps:
    - security and pentest tools;
    - DeFi and wallet skills;
    - documentation quoting attacks;
    - base64 or long URLs in docs;
    - Unix timestamps;
    - telemetry and update calls;
    - non-live fixture credentials;
    - LD_PRELOAD-style workarounds (earlier note).

    Each guard should down-weight only the specific trap, never a Critical chain.

### Gaps
- No paper measured an evasion-resistant *rule* chain against an adaptive attacker. The adaptive studies (Pretext, ColluSkill, SkillMutator, SkillCloak) attacked existing scanners. The defences that were measured against adaptive or transferred attacks were dynamic (SkillDetonate), cross-skill (ChainGuard), multimodal (ExecScan) or distilled LLM (SkillMutator).
- No paper reports the benign base rate of the proposed stub, prerequisite or prose source→sink rules. That rate is required before these become blocking rules rather than escalation triggers.
- Anti-sandbox behaviour, time bombs and remote-mutable payloads have no measured detection rate in any paper read here.
