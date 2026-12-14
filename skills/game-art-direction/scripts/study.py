"""Build an offline art comparison. No network requests or third-party modules."""
import argparse
import base64
from html import escape
from pathlib import Path
import sys

PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#151716;color:#f9f3df;font:16px/1.5 system-ui,sans-serif}
main{max-width:1260px;padding:26px 4vw 40px;margin:auto}small{color:#d6a790;text-transform:uppercase;letter-spacing:.18em;font-size:12px}
h1{font:400 clamp(28px,4vw,48px)/1.14 Georgia,serif;margin:8px 0 20px}
header,section,nav{display:flex;gap:14px;align-items:center;flex-wrap:wrap}
header{justify-content:space-between}section{margin:16px 0}
select,button{background:#272b29;color:inherit;border:1px solid #5b5e51;border-radius:4px;padding:8px;font:inherit;max-width:100%}
select{margin-left:4px;max-width:65vw}button{cursor:pointer}label{font-size:14px}
input{accent-color:#d59c79}input[type=range]{display:block;width:100%;margin:10px 0;cursor:ew-resize}
figure{margin:0 auto;background:#0c100f;position:relative;overflow:hidden}
figure img{width:100%;display:block}#b{height:100%;position:absolute;inset:0;object-fit:contain;background:#0c100f}
.gray img{filter:grayscale(1)}.narrow figure{max-width:360px}
#split{background:#ffeed8;position:absolute;top:0;height:100%;width:1px;box-shadow:0 0 4px #000}
#mask{display:none;position:absolute;inset:0;border-top:clamp(15px,5vw,58px) solid #121817cc;background:linear-gradient(transparent 80%,#151f1eca 80%)}
.hud #mask{display:block}.narrow #mask{border-top-width:20px}
article{display:grid;grid-template-columns:1fr 1fr;gap:15px;color:#d2d5c9}
p{margin:8px 0}strong{color:#ecc29c;display:block;font-weight:500}
nav{margin-top:16px;display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));align-items:stretch}
nav button{font-size:13px;background:transparent;border:1px solid transparent;text-align:left}
nav button[aria-pressed=true]{border-color:#d59c79}nav img{width:100%;aspect-ratio:16/9;object-fit:contain;display:block;margin-bottom:7px}
footer{color:#a4aca2;font-size:14px;margin-top:14px}
@media(max-width:600px){article{grid-template-columns:1fr;gap:0}header,section{gap:8px}}
</style></head><body><main>
<header><div><small>Art direction study</small><h1>__TITLE__</h1></div>
<section><label><input id="gray" type="checkbox"> Grayscale</label><label><input id="narrow" type="checkbox"> 360 px</label><label><input id="hud" type="checkbox"> HUD guide</label></section></header>
<section><label>Left <select id="left"></select></label><button id="swap">Swap</button><label>Right <select id="right"></select></label><button id="pair">Compare</button></section>
<figure><img id="a" alt=""><img id="b" alt=""><div id="mask"></div><div id="split"></div></figure>
<input type="range" min="0" max="100" value="50" id="slider" aria-label="Visible percentage of left image">
<article aria-live="polite"><p id="na"></p><p id="nb"></p></article>
<nav aria-label="Inspect a frame">__CARDS__</nav>
<footer>Select a thumbnail for a single frame. Compare restores the split view. Move the slider to inspect each side. The HUD guide is approximate.</footer>
</main>
<script>
const el=id=>document.getElementById(id)
const cards=Array.from(document.querySelectorAll('nav button'))
const slider=el('slider'), left=el('left'), right=el('right')
function wipe(){
  const pos=slider.value+'%'
  el('b').style.clipPath='inset(0 0 0 '+pos+')'
  el('split').style.left=pos
  el('split').hidden=slider.value==='100'||slider.value==='0'
  el('na').hidden=slider.value==='0'
  el('nb').hidden=slider.value==='100'
  cards.forEach((c,i)=>c.setAttribute('aria-pressed',String(i===left.selectedIndex&&slider.value!=='0'||i===right.selectedIndex&&slider.value!=='100')))
}
function update(value=50){
  for(const [id,choice] of [['a',left],['b',right]]){
    const card=cards[choice.selectedIndex],label=card.textContent.trim()
    el(id).src=card.querySelector('img').src
    el(id).alt=label
    const title=document.createElement('strong')
    title.textContent=label
    el('n'+id).replaceChildren(title,document.createTextNode(card.dataset.note))
  }
  slider.value=value
  wipe()
}
cards.forEach((card,i)=>{
  for(const choice of [left,right])choice.add(new Option(card.textContent.trim(),i))
  card.onclick=()=>{if(right.selectedIndex===i)right.selectedIndex=left.selectedIndex;left.selectedIndex=i;update(100)}
})
right.selectedIndex=1
left.onchange=right.onchange=el('pair').onclick=()=>update()
el('swap').onclick=()=>{const i=left.selectedIndex;left.selectedIndex=right.selectedIndex;right.selectedIndex=i;update()}
slider.oninput=wipe
for(const name of ['gray','hud','narrow'])el(name).onchange=()=>document.body.classList.toggle(name,el(name).checked)
update()
</script></body></html>
"""


def pairs(entries):
    result = {}
    for entry in entries:
        label, separator, value = entry.partition("=")
        if not separator or not label.strip() or not value or label in result:
            raise ValueError("use a unique nonempty Label=Value")
        result[label] = value
    return result


def build(title, images, notes):
    if len(images) < 2 or not notes.keys() <= images.keys():
        raise ValueError("supply at least two images and match notes to labels")
    cards = []
    for label, name in images.items():
        data = Path(name).read_bytes()
        if data.startswith(b"\x89PNG\r\n\x1a\n"):
            mime = "png"
        elif data.startswith(b"\xff\xd8\xff"):
            mime = "jpeg"
        elif data.startswith(b"RIFF") and data[8:12] == b"WEBP":
            mime = "webp"
        else:
            raise ValueError(f"unsupported image format for {label}")
        src = base64.b64encode(data).decode("ascii")
        note = escape(notes.get(label, ""))
        cards.append(f'<button data-note="{note}"><img alt="" src="data:image/{mime};base64,{src}">{escape(label)}</button>')
    first, last = PAGE.split("__CARDS__")
    return first.replace("__TITLE__", escape(title)) + "".join(cards) + last


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("images", nargs="+", metavar="LABEL=PATH")
    parser.add_argument("--note", action="append", default=[], metavar="LABEL=COMMENT")
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--title", default="Visual studies")
    args = parser.parse_intermixed_args()
    try:
        if args.out.suffix.lower() != ".html":
            raise ValueError("output must end in .html")
        result = build(args.title, pairs(args.images), pairs(args.note))
        with args.out.open("x", encoding="utf-8") as stream:
            stream.write(result)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
