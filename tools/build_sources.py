import re,glob,collections,sys,os
os.chdir(sys.argv[1])
files=sorted(glob.glob('[0-9][0-9]-*.md'))
pat=re.compile(r'\[([^\]]+)\]\((<[^>]+>|[^)\s]+)\)')
grade=re.compile(r'\[(확인|2차|추론)[^\]]*\]')
ext=collections.OrderedDict(); internal=collections.OrderedDict()
for f in files:
    ch=f[:2]
    for line in open(f):
        for m in pat.finditer(line):
            text,url=m.group(1),m.group(2).strip('<>')
            if url.startswith('http'):
                d=ext.setdefault(url,{'texts':collections.Counter(),'ch':set(),'g':collections.Counter()})
                d['texts'][text]+=1; d['ch'].add(ch)
                after=grade.search(line,m.end()); 
                g=after.group(1) if after else None
                if not g:
                    befs=list(grade.finditer(line,0,m.start())); g=befs[-1].group(1) if befs else None
                if g: d['g'][g]+=1
            elif not re.match(r'^\d\d-',url) and not url.startswith('#'):
                internal.setdefault(url.split('#')[0],set()).add(ch)
CATS=[
 ('비텐서·체인·서브넷 경제', ['bittensor.com','docs.bittensor.com','github.com/opentensor','raw.githubusercontent.com/opentensor','taostats.io','taodaily.io','subnetatlas.com','samikassab.substack.com','defi0xjeff.substack.com','bitcast.substack.com','pineanalytics.substack.com','falconx.io','cryptobriefing.com','docs.ridges.ai','github.com/AffineFoundation','github.com/sundae-bar','pypi.org/project/bittensor','raw.githubusercontent.com/Bitsec-AI','raw.githubusercontent.com/unarbos','raw.githubusercontent.com/talkheadai','raw.githubusercontent.com/gradients-ai','theblock.co','stepsecurity.io','decrypt.co','buttondown.com','podcasts.apple.com']),
 ('스킬 생태계·레지스트리·에이전트 플랫폼', ['docs.openclaw.ai','openclaw.ai','github.com/openclaw','skills.sh','vercel.com','agentskills.io','code.claude.com','anthropic.com','openai.com','developers.openai.com','clawhubtrends.com','betterclaw.io','docs.github.com','github.blog']),
 ('과제 확장 대상 (MCP·확장·워크플로)', ['registry.modelcontextprotocol.io','modelcontextprotocol.io','open-vsx.org','registry.npmjs.org','api.n8n.io','nuget.org','apideck.com','github.com/microsoft/vsmarketplace','gravitee.io']),
 ('사고·위협 보고', ['stepsecurity.io/blog/mini-shai-hulud','snyk.io','thehackernews.com','socket.dev','unit42.paloaltonetworks.com','paloaltonetworks.com','labs.zenity.io','research.checkpoint.com','research.jfrog.com','koi','bleepingcomputer.com','theregister.com','techcrunch.com','cyberscoop.com','csoonline.com','itbrew.com','techzine.eu','checkmarx.com','endorlabs.com','blog.trailofbits.com','matrix.tencent.com','daniel.haxx.se','blog.virustotal.com','grayswan.ai','startupfortune.com']),
 ('학술 연구·데이터셋', ['arxiv.org','ar5iv.labs.arxiv.org','openreview.net','ijcai.org','huggingface.co','github.com/lawrence3699']),
 ('보안 업계·평가 기관·표준·도구', ['theblock.co/news/regulation/2026-05-13-immufefi','theblock.co/amp/post/301025','amtso.org','av-test.org','av-comparatives.org','selabs.uk','nist.gov','itl.nist.gov','owasp.org','ossf.github.io','raw.githubusercontent.com/ossf','cloudsecurityalliance.org','pypistats.org','pypi.org','github.com','darpa.mil','benchmarklist.com','letsencrypt.org']),
 ('연산·인프라', ['docs.nvidia.com','runpod.io','koyeb.com','e2b.dev','borowiecki.dev']),
 ('마케팅·소셜 플랫폼·광고 정책', ['theblock.co/post/346027','theblock.co/post/374119','docs.x.com','transparency.meta.com','en-gb.facebook.com','opentweet.io','engadget.com','opentermsarchive.org','thehiveindex.com','meetedgar.com','socialinsider.io','quid.com','blog.hootsuite.com','webfx.com','indiehackers.com','dataconomy.com','beincrypto.com','simonwillison.net','simonw.substack.com','app.daily.dev','ponemonsullivanreport.com','survey.stackoverflow.co','gethrbr.com']),
 ('법·규제', ['legislation.gov.uk','caselaw.findlaw.com']),
]
def cat(u):
    h=re.sub(r'^https?://(www\.)?','',u)
    best=None;bl=-1
    for i,(name,keys) in enumerate(CATS):
        for k in keys:
            if (h.startswith(k) or h.split('/')[0]==k) and len(k)>bl: best,bl=i,len(k)
    return best
groups=collections.defaultdict(list); other=[]
for u,d in ext.items():
    c=cat(u); (groups[c] if c is not None else other).append((u,d))
out=['# 출처 목록','','> 독자: 팀 내부 · 공개 범위: 내부 전용 · 작성 2026-12-01 · 묶음 00–10장의 외부 링크를 자동으로 모으고 주제별로 나눈 것',
'','**읽는 법**: 각 줄은 `링크 — 인용한 장 · 인용 문장의 근거 등급`이다. 등급은 그 링크가 나온 문장(또는 표 행)에 붙은 표시를 기계적으로 읽은 것이라, 한 링크가 여러 등급으로 인용되면 모두 적는다. 등급 뜻: [확인] 원문 확인 / [2차] 2차 보도 / [추론] 우리 계산·추론. 링크 본문은 각 장에서 다시 확인한다.','',
f'외부 링크 {len(ext)}개, 내부 문서 {len(internal)}개.','']
def line(u,d):
    t=d['texts'].most_common(1)[0][0]
    chs=', '.join(sorted(d['ch'])); gs='/'.join(f'[{g}]' for g,_ in d['g'].most_common()) or '등급 표시 없음'
    return f'- [{t}]({u}) — {chs}장 · {gs}'
for i,(name,_) in enumerate(CATS):
    if not groups[i]: continue
    out+=[f'## {name} ({len(groups[i])})','']
    out+=[line(u,d) for u,d in sorted(groups[i],key=lambda x:(min(x[1]['ch']),x[0]))]+['']
if other:
    out+=[f'## 기타 ({len(other)})','']+[line(u,d) for u,d in other]+['']
out+=['## 내부 문서 (이 저장소)','','묶음이 기대는 원본 노트·보고서다. 외부 출처의 원문 인용과 계산 과정은 여기에 있다.','']
for p,chs in sorted(internal.items(),key=lambda x:x[0]):
    shown=p.replace('../','')
    note=' (git 제외: 로컬 subtensor 소스 사본)' if shown.startswith('ref/') else ''
    if not os.path.exists(p): note+=' **[파일 없음]**'
    out.append(f'- [{shown}](<{p}>) — {", ".join(sorted(chs))}장{note}')
out+=['','## 다시 만드는 법','','장에 링크를 더하거나 고친 뒤에는 이 목록을 다시 만든다. 생성 스크립트는 저장소의 `tools/build_sources.py`다.','',
'```','# 37-research 저장소 루트에서','python3 tools/build_sources.py bundle > bundle/sources.md','```','']
print('\n'.join(out))
print(len(other),'other',file=sys.stderr)
for u,d in other: print('OTHER',u,file=sys.stderr)
