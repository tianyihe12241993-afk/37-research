#!/usr/bin/env python3
"""Bundle every research document of 37-research into ONE Markdown file.

Usage:  python3 tools/build_all_in_one.py <repo_root> <front_matter.md> <out.md>

- Concatenates the documents listed in PARTS, in that order.
- Demotes each document's headings by 2 levels (fence-aware) so the bundle has one outline.
- Rewrites relative links that point at another bundled document into in-file anchors.
- Drops byte-identical duplicates (keeps the first, notes the duplicate).
- Collects every external http(s) URL into one deduplicated source appendix,
  grouped by topic (categories reused from tools/build_sources.py) with the citing documents.
"""
import ast, collections, datetime, hashlib, os, re, sys

ROOT, FRONT, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.chdir(ROOT)

RN1 = 'research_notes/스킬 검사 서브넷 타당성 연구'
RN2 = 'research_notes/에이전트 스킬 보안 문헌과 시장'

# (part title, part intro, [(code, path)])
PARTS = [
    ('제0부. 저장소 안내와 진행 현황',
     '저장소 구성과 공개본 규칙(README), 지금 어디까지 했나(TODO).',
     [('README', 'README.md'), ('TODO', 'TODO.md')]),
    ('제1부. 연구 묶음 (bundle 00–10장 + 출처)',
     '팀·고객 설명용으로 정리한 본문이다. 12-01 사용자 지시 이전에 쓴 것이므로 제2부와 앞쪽 "정정 사항"이 우선한다.',
     [('B00', 'bundle/00-summary.md'), ('B01', 'bundle/01-mission.md'), ('B02', 'bundle/02-problem.md'),
      ('B03', 'bundle/03-feasibility.md'), ('B04', 'bundle/04-tasks.md'), ('B05', 'bundle/05-why-bittensor.md'),
      ('B06', 'bundle/06-value.md'), ('B07', 'bundle/07-dev-flow.md'), ('B08', 'bundle/08-risks.md'),
      ('B09', 'bundle/09-task-supply.md'), ('B10', 'bundle/10-marketing.md'), ('BSRC', 'bundle/sources.md')]),
    ('제2부. 12-01 사용자 지시 이후 연구 (최신)',
     'SN61과 흐름 겹침(V·Y), 우리만의 것(W·Z), 공개 벤치마크(U·Z), 이름(X). 벤치마크 첫 생각(T)도 여기 둔다.',
     [('T', 'notes/T_benchmark_design_idea_20261201.md'), ('U', 'notes/U_public_benchmarks_20261201.md'),
      ('V', 'notes/V_sn61_overlap_archetypes_20261201.md'), ('W', 'notes/W_own_assets_20261201.md'),
      ('X', 'notes/X_name_candidates_20261201.md'), ('Y', 'notes/Y_flow_alternatives_20261201.md'),
      ('Z', 'notes/Z_c4_novelty_20261201.md')]),
    ('제3부. 설계 v0',
     '덱과 공개 저장소 37 v0.1.0의 바탕이 된 설계 문서.',
     [('D1', 'design/DESIGN_KO.md'), ('D2', 'design/SKILL_SCANNER_DETAIL_KO.md')]),
    ('제4부. 심층 조사 보고서 2편',
     '조사원 여러 명의 노트(제6부)를 합친 보고서. 일부 수치는 뒤의 정정 기록(N·Q)으로 고쳐졌다.',
     [('R1', 'reports/스킬 검사 서브넷 타당성 연구.md'), ('R2', 'reports/에이전트 스킬 보안 문헌과 시장.md')]),
    ('제5부. 작업 노트 A–S',
     '서브넷 지형, 시장, 실측(K), 설계 참고(L), Codex 공동조사·검토(M·O·P·S), 정정 기록(N·Q), 묶음 개요(R).',
     [('A', 'notes/A_sn24.md'), ('B', 'notes/B_landscape.md'), ('C', 'notes/C_market.md'),
      ('D', 'notes/D_refresh_20261201.md'), ('E', 'notes/E_recent_subnets_20261201.md'),
      ('F', 'notes/F_competition_map_20261201.md'), ('G', 'notes/G_agent_demand_20261201.md'),
      ('H', 'notes/H_agent_deployment_20261201.md'), ('K', 'notes/K_data_baseline_20261201.md'),
      ('L', 'notes/L_design_refs_20261201.md'), ('M', 'notes/M_codex_coresearch_20261201.md'),
      ('N', 'notes/N_corrections_20261201.md'), ('O', 'notes/O_codex_review_20261201.md'),
      ('P', 'notes/P_codex_bundle_coresearch_20261201.md'), ('Q', 'notes/Q_bundle_corrections_20261201.md'),
      ('R', 'notes/R_bundle_outline_20261201.md'), ('S', 'notes/S_codex_bundle_review_20261201.md')]),
    ('제6부. 조사원 원본 노트',
     '제4부 보고서의 원자료. 영어·한국어가 섞여 있다. 정정 전 수치가 그대로 남아 있으니 인용할 때는 앞쪽 정정 사항을 먼저 본다.',
     [('RN1-' + k, f'{RN1}/{f}.md') for k, f in [
         ('feas', 'feasibility_data'), ('fit', 'bittensor_fit'), ('dev', 'dev_flow'), ('tex', 'task_examples'),
         ('tsup', 'task_supply'), ('texp', 'task_expansion'), ('labs', 'test_labs_analogy'),
         ('stake', 'stakeholders_messaging'), ('mxf', 'marketing_x_facebook'), ('mpb', 'marketing_playbook_deep'),
         ('codex', 'codex_independent'), ('corr', 'corrections_main_session')]] +
     [('RN2-' + k, f'{RN2}/{f}.md') for k, f in [
         ('inc', 'incidents'), ('data', 'datasets_taxonomy'), ('det', 'detection_evasion'),
         ('def', 'defenses_platforms'), ('vend', 'vendors_buyers_pain')]]),
]

FENCE = re.compile(r'^\s*(```|~~~)')
HEAD = re.compile(r'^(#{1,6})(\s)')
MDLINK = re.compile(r'(!?)\[([^\]]*)\]\((<[^>]+>|[^)\s]+)((?:\s+"[^"]*")?)\)')
BARE = re.compile(r'https?://[^\s<>()\[\]`"\'|]+')


def anchor(code):
    return 'doc-' + re.sub(r'[^a-z0-9-]', '-', code.lower())


path2code = {os.path.normpath(p): c for _, _, docs in PARTS for c, p in docs}
missing = [p for p in path2code if not os.path.exists(p)]
if missing:
    sys.exit('missing: ' + ', '.join(missing))


def demote_and_relink(text, src):
    out, in_fence = [], False
    base = os.path.dirname(src)
    for line in text.split('\n'):
        if FENCE.match(line):
            in_fence = not in_fence
            out.append(line)
            continue
        if in_fence:
            out.append(line)
            continue
        m = HEAD.match(line)
        if m:
            line = '#' * min(6, len(m.group(1)) + 2) + line[len(m.group(1)):]

        def fix(mm):
            bang, txt, url, title = mm.groups()
            u = url.strip('<>')
            if u.startswith(('http://', 'https://', 'mailto:', '#')):
                return mm.group(0)
            target = os.path.normpath(os.path.join(base, u.split('#')[0]))
            if target in path2code:
                return f'{bang}[{txt}](#{anchor(path2code[target])})'
            return mm.group(0)
        out.append(MDLINK.sub(fix, line))
    return '\n'.join(out)


def clean_url(u):
    u = u.strip('<>')
    while u and u[-1] in '.,;:*_~':
        u = u[:-1]
    if u.count(')') > u.count('('):
        u = u.rstrip(')')
    return u


# categories from the existing per-bundle sources builder
src = open('tools/build_sources.py', encoding='utf-8').read()
CATS = None
for node in ast.parse(src).body:
    if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', '') == 'CATS':
        CATS = ast.literal_eval(node.value)
assert CATS, 'CATS not found in build_sources.py'


def cat(u):
    h = re.sub(r'^https?://(www\.)?', '', u)
    best, bl = None, -1
    for i, (_, keys) in enumerate(CATS):
        for k in keys:
            if (h.startswith(k) or h.split('/')[0] == k) and len(k) > bl:
                best, bl = i, len(k)
    return best


urls = collections.OrderedDict()   # url -> {'title': str|None, 'codes': list}
seen_hash, body, toc, stats = {}, [], [], []

for ptitle, pintro, docs in PARTS:
    pa = 'part-' + str(len(toc))
    toc.append((ptitle, pa, []))
    body.append(f'\n\n---\n\n<a id="{pa}"></a>\n\n# {ptitle}\n\n{pintro}\n')
    for code, path in docs:
        raw = open(path, encoding='utf-8').read()
        h = hashlib.sha256(raw.encode()).hexdigest()
        a = anchor(code)
        toc[-1][2].append((code, path, a))
        if h in seen_hash:
            body.append(f'\n<a id="{a}"></a>\n\n## [{code}] `{path}`\n\n'
                        f'*내용이 [{seen_hash[h]}](#{anchor(seen_hash[h])})와 바이트 단위로 같아서 생략했다.*\n')
            stats.append((code, path, len(raw.encode()), 'dup of ' + seen_hash[h]))
            continue
        seen_hash[h] = code
        stats.append((code, path, len(raw.encode()), ''))
        # sources: markdown links first (keep their text), then bare URLs
        in_fence = False
        for line in raw.split('\n'):
            if FENCE.match(line):
                in_fence = not in_fence
            for mm in MDLINK.finditer(line):
                u = clean_url(mm.group(3))
                if u.startswith(('http://', 'https://')):
                    d = urls.setdefault(u, {'title': None, 'codes': []})
                    t = mm.group(2).strip()
                    if t and not d['title'] and not t.startswith('http'):
                        d['title'] = t
                    if code not in d['codes']:
                        d['codes'].append(code)
            stripped = MDLINK.sub('', line)
            for mm in BARE.finditer(stripped):
                u = clean_url(mm.group(0))
                if len(u) < 12:
                    continue
                d = urls.setdefault(u, {'title': None, 'codes': []})
                if code not in d['codes']:
                    d['codes'].append(code)
        body.append(f'\n<a id="{a}"></a>\n\n## [{code}] `{path}`\n\n' + demote_and_relink(raw, path).strip() + '\n')

# ---- source appendix
groups = collections.defaultdict(list)
for u, d in urls.items():
    groups[cat(u)].append((u, d))
app = ['\n\n---\n\n<a id="sources-all"></a>\n\n# 부록. 통합 출처 목록\n',
       f'이 파일에 들어간 모든 문서에서 외부 링크(http/https)를 기계적으로 모아 중복을 없앤 것이다. '
       f'모두 **{len(urls)}개**. 각 줄은 `링크 — 인용한 문서 코드`이고, 코드는 맨 앞 목차와 같다. '
       f'분류는 `tools/build_sources.py`의 주제 분류를 그대로 쓰고, 맞는 분류가 없으면 "기타"에 도메인별로 둔다. '
       f'근거 등급([확인]/[2차]/[추론])은 각 문서 본문에서 본다. 링크가 아직 살아 있는지는 다시 확인하지 않았다.\n']
order = list(range(len(CATS))) + [None]
for gi in order:
    items = groups.get(gi, [])
    if not items:
        continue
    name = CATS[gi][0] if gi is not None else '기타'
    app.append(f'\n## {name} ({len(items)})\n')
    if gi is None:
        items.sort(key=lambda x: (re.sub(r'^https?://(www\.)?', '', x[0]).split('/')[0], x[0]))
    for u, d in items:
        label = d['title'] or re.sub(r'^https?://(www\.)?', '', u)[:90]
        label = label.replace('[', '(').replace(']', ')')
        app.append(f'- [{label}]({u}) — {", ".join(d["codes"])}')

# ---- table of contents
toc_lines = ['\n<a id="toc"></a>\n\n# 목차\n',
             '| 코드 | 문서 | 크기 |', '|---|---|---|']
size = {c: (s, note) for c, p, s, note in stats}
for ptitle, pa, docs in toc:
    toc_lines.append(f'| | **[{ptitle}](#{pa})** | |')
    for code, path, a in docs:
        s, note = size[code]
        toc_lines.append(f'| [{code}](#{a}) | `{path}` | {s/1024:.0f} KB{" (" + note + ")" if note else ""} |')
toc_lines.append('| | **[부록. 통합 출처 목록](#sources-all)** | |')

stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%MZ')
front = open(FRONT, encoding='utf-8').read().rstrip().replace('{{STAMP}}', stamp) + '\n'
text = front + '\n'.join(toc_lines) + '\n' + ''.join(body) + '\n'.join(app) + '\n'
open(OUT, 'w', encoding='utf-8').write(text)
print(f'docs={len(stats)} dups={sum(1 for s in stats if s[3])} urls={len(urls)} '
      f'bytes={len(text.encode())} lines={text.count(chr(10))}')
for gi in order:
    if groups.get(gi):
        print(' ', CATS[gi][0] if gi is not None else '기타', len(groups[gi]))
