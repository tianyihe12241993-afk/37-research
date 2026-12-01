# Corrections log — skill-scanner research (2026-12-01)

Each entry: claim, who said it, the check, verdict.

1. ClawHub VirusTotal scanning — CURRENT?
   - Claude researcher (defenses_platforms.md) described VT as part of the live ClawHub pipeline (since 2026-02-07, daily rescans).
   - Codex (M_codex_coresearch) said VT was RETIRED in clawhub v0.26.0.
   - Main-session check 09:42Z via web-fetch of https://github.com/openclaw/clawhub/releases/tag/v0.26.0 :
     "Security: retire VirusTotal entirely..." changelog 0.26.0 - 2026-11-12 (page shows released 13 Nov). The in-publish static scan
     was also removed ("duplicated the ClawScan pre-publication gate"). No replacement named; ClawScan is the only gate mentioned.
   - VERDICT: Codex correct. Since 2026-11-12/13, ClawHub's pre-publication gate = ClawScan (LLM agent) only, per release notes.
     SkillSpector/Tencent A.I.G. status after 0.26.0 NOT verified.
2. arXiv 2601.10338 "86.7% precision / 82.5% recall"
   - Our earlier user-facing text (SKILL_SCANNER_DETAIL_KO.md) implied malicious-skill detection on 31k skills.
   - Codex: that figure is VULNERABILITY detection on a 200-skill validation sample (31,132 analysed of 42,447 collected).
   - VERDICT: correct our wording (not yet re-checked by me against the paper body).
3. 0.52% (arXiv 2603.16572) = 15 of 2,887 scanner-flagged items, not a corpus base rate (both Claude R1 and Codex agree).
4. SkillDetonate "97% @ 2% FPR" = 96.7% on 3 SkillJect forms; real executable wild recall 87.3% (Claude R2 and Codex agree).
5. ClawHavoc counts 341/824/1,184/2,200 = different collections/snapshots, not a growth series (Claude R3 and Codex agree).

## Round 2 — Codex adversarial review (notes/O_codex_review_20261201.md), checked by main session 10:05–10:10Z via web-fetch
Legend: V = I saw the sentence verbatim; S = only the fetch tool's extracted summary of the page; X = could not check.

6. ClawHub pipeline today. My round-1 fix ("ClawScan LLM is the only gate") was TOO STRONG. docs.openclaw.ai/clawhub/security-audits (undated) [V]:
   the audit page "combines: 1. SkillSpector 2. A.I.G 3. Risk analysis"; risk analysis = ClawScan (final verdict, pre-publication gate);
   A.I.G "supplying supporting evidence to ClawScan ... does not issue ClawHub's final verdict or independently block installation";
   ".pyc/.pyo/.pyd" rejected before A.I.G (until a Tencent CVE fix). v0.26.0 (2026-11-12): VirusTotal retired + in-publish static scan removed [V].
   v0.27.0 (2026-11-17): "legacy pre-publication scanners" still referenced, unnamed [V]. No execution sandbox [V NOT FOUND]. ClawScan model not named.
   CORRECT TEXT: final verdict = ClawScan (LLM); SkillSpector + A.I.G = evidence; .pyc hard reject; VT + static scan retired; no execution.
7. "No paper reports recall at fixed FPR / threshold sweeps" -> WRONG. SkillScreen (arXiv 2610.17727 v4, 2026-11-21) has threshold sweeps (App. C)
   and recall-FPR curves (App. J) incl. source-disjoint test [V refs]; verbatim point 95.4% recall @ 1.3% FPR (findings-only, MSD) [V];
   99.02% @ 0.33% on 811 packages [S only]. Partial AUROC: NOT FOUND (AUROC + AP only). -> our differentiator is NOT "first low-FPR metric";
   it is fresh/hidden/continuously-refreshed items + prespecified operating point + verified labels.
8. "Public FPRs use only 60–502 benign" -> WRONG. MalSkillBench uses 4,000 matched benign [V]; FP Cisco-LLM 1,465, Snyk 82, VT 4 per 4,000 [S].
9. "No one measured repeat-run variability" -> WRONG. arXiv 2611.30913 ran each detector 3x; verdicts changed for 57.4% (SkillSpector) / 64.3% (A.I.G) of MalWild [S].
   Its best overall detector is community skill-vetter+Qwen3.6 (miss 7.0%, FP 6.3%) [V]; best HUB-ADOPTED = Cisco skill-scanner+Qwen3.6 (4.9% / 17.8%) [V]. Dataset 886 mal + 591 benign (Table II) [V].
10. "Scan price is ~0 / all public scan tools free" -> WRONG as absolute. SkillAudit $0.05/deep scan, $0.10/batch of 20 (USDC; one individual; counter shows 0 scans) [V];
    SkillGuard.dev Pro $8/month, Enterprise $99/month [V]. No evidence of volume. Registry payment terms: still unknown.
11. "No platform executes skills before listing" -> WRONG as universal. AgenticSkills (200 skills) since Nov 2026 installs + runs submissions on
    disposable machines, records network, person decides [V]. At ClawHub, skills.sh, Claude/OpenAI/Cursor directories: no execution gate found.
12. skills.sh: partners now Gen, Socket, Snyk, Runlayer, ZeroLeaks; "Audits are generated automatically after a skill is installed for the first time" [V].
    So skills.sh audits are POST-first-install, not a publication gate.
13. "~86% one template" -> SCOPE. MalSkillBench wild set of 703: 607 (86.3%) dependency impersonation, 609 (86.6%) malware delivery, two accounts 569 (81%) [S, abstract V].
    It is one curated sample's composition, not an ecosystem frequency.
14. "0.3% prevalence" -> SCOPE. MASB 157/98,380 = 0.16% and MalSkills 400/150,108 = 0.27% are CONFIRMED DISCOVERIES (misses unknown). 0.3% is a scenario, not a measurement.
15. Label-noise estimate: 1.7–6.3 expected malicious in the 1,050 RANDOM stratum (not 5–18 in 3,000) [arithmetic, Codex; I agree].
16. SkillDetonate 90.5% recall (622 packed wild) and 0% FPR (0/50 packed synthetic benign) are DIFFERENT populations [Codex PRIMARY; not re-checked by me].
17. Adaptive evasion: SkillCloak >=90% vs 8 scanners on 1,613 IOC-matched (noisy) entries; structural obfuscation varies (e.g. 67.7% Vigile);
    Pretext 97%->77% are maxima across configs, adaptive detector FPR up to 62% [Codex PRIMARY; not re-checked].
18. Koi acquisition price: report "~$400M [2nd]"; Codex says PANW 10-Q = $231M, closed 2026-04-14. PDF 403 for me [X]. -> state as "reported figures disagree".
19. Location ground truth: Skill-Inject records insertion positions [Codex PRIMARY; not re-checked]. -> "no span annotations for WILD multi-file attacks".
20. Existing comparison products: skillscan.sh (frozen methodology), Tencent SkillTrustBench leaderboard (fixed subset), Spellwarden (pinned corpora) [Codex; not re-checked].
    Still none found that is hidden + continuously refreshed + third-party.
21. Bittensor: SN121 sundae_bar reads full SKILL.md bundles and gates evaluation gaming — not malware verdicts on third-party skills. "No skill-malware subnet" holds.
DESIGN IMPACT (main-session judgment): (a) FPR threshold must be set on the RANDOM benign stratum, hard-negative FPR reported/penalised separately (pooled
   FPR over an enriched pool is not a production FPR); (b) value claim = hidden, fresh, refreshed, verified labels — not "first low-FPR metric";
   (c) market has tiny paid offers and one execution-testing directory; buyer still unverified.
