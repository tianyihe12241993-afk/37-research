"""Build a local harness page that measures whether each slide fits the 1920x1080 canvas.

Usage (from this folder):
    python3 fit_check.py ~/deckcheck-tmp/harness.html
    /snap/bin/firefox --headless --window-size=1920,700 \
        --screenshot ~/deckcheck-tmp/report.png file://$HOME/deckcheck-tmp/harness.html

The screenshot shows one line per slide: "<id> B<px below the safe area> R<px past the right edge>".
B0 R0 means it fits. The snap Firefox cannot read /tmp, so write the harness under $HOME.
Approximation only: the Slides type's own page may reset margins and table styles differently.
"""
import json
import pathlib
import sys

here = pathlib.Path(__file__).resolve().parent
out = pathlib.Path(sys.argv[1]).expanduser()
deck = json.loads((here / "deck.json").read_text())
css = (here / "deck.css").read_text()
sections = "\n".join((here / "slides" / f"{i}.html").read_text() for i in deck["order"])

page = f"""<!doctype html><html><head><meta charset="utf-8">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600&display=block">
<style>html,body{{margin:0}} p,h1,h2,h3,table{{margin:0}} table{{border-collapse:collapse}}
th,td{{text-align:left;padding:10px 14px;border-bottom:2px solid #D8D0C0;vertical-align:top}}
aside{{display:none}} body{{counter-reset:page}}</style>
<style>{css}</style>
<style>.rise{{animation:none!important}} section{{width:1920px;height:1080px;position:relative;overflow:hidden}}</style>
</head><body><pre id="out" style="font:20px monospace;background:#fff;margin:0;padding:10px">pending</pre>
{sections}
<script>
function measure(){{
  const res=[];
  document.querySelectorAll('section').forEach(s=>{{
    const r=s.getBoundingClientRect(); const dark=s.classList.contains('dark');
    const limB=r.top+1080-(dark?128:160); const limR=r.left+1920-128;
    let b=0, rr=0;
    s.querySelectorAll('*').forEach(e=>{{
      if(e.closest('.foot')||e.closest('aside')) return;
      const q=e.getBoundingClientRect(); if(q.height===0) return;
      b=Math.max(b,q.bottom-limB); rr=Math.max(rr,q.right-limR);
    }});
    res.push(s.id+' B'+Math.round(b)+' R'+Math.round(rr));
  }});
  document.getElementById('out').textContent=res.join('\\n');
}}
window.addEventListener('load',()=>{{measure(); document.fonts.ready.then(measure);}});
</script></body></html>"""
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(page)
print(out)
