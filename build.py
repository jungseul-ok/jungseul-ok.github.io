"""Generate a portable, static GitHub Pages homepage with Python 3."""
import json, re, base64
from pathlib import Path
from html import escape as esc
from figures import figure
root=Path(__file__).resolve().parent
def read(name): return (root/name).read_text(encoding='utf-8')
def link(url,name):
    assert url.startswith(('https://','http://'))
    return f'<a href="{esc(url)}">{esc(name)}</a>'
def year(p):
    return int(re.search('20[0-9]{2}',p['venue'])[0])

def row(p):
    authors=esc(p['authors']).replace('Jungseul Ok','<strong>Jungseul Ok</strong>')
    venue=esc(p['venue'])
    if p['kind']=='Invited': venue+=' · Invited'
    links=''.join(link(url,label) for label,url in p['extra'])
    controls=''
    if p['id']==39:
        controls='<label><input aria-label="Illustrative time horizon" type="range" min="10" max="165" value="100"><output>T = 100</output></label><figcaption></figcaption>'
    visual=figure(p) if not p.get('image') else f'<img style="width:100%" loading="lazy" src="{esc(p["image"])}" alt="{esc(p.get("alt",""))}">'
    return f"""<article id="paper-{p['id']}" data-year="{year(p)}" data-topics="{' '.join(p['topics'])}">
<figure>{visual}{controls}</figure>
<div><h3>{link(p['url'],p['title'])}</h3>
<p class="authors">{authors}</p>
<p class="venue"><i>{venue}</i></p>
<div class="links">{links}</div>
<p class="summary">{esc(p['summary'])}</p></div></article>"""
papers=json.loads(read('publications.json'))
profile=json.loads(read('profile.json'))
topics={'':'All','agent':'Agentic AI','physical':'Physical AI','security':'AI Security & Privacy','human':'Human-Centered AI','foundations':'Foundations of ML'}
buttons=''.join(f'<button type="button" data-topic="{key}" aria-pressed="{str(not key).lower()}">{esc(value)}</button>' for key,value in topics.items())
assert len({p['id'] for p in papers})==len(papers)
assert all(set(p['topics']) <= (topics.keys()-{''}) and p['summary'] for p in papers)
papers.sort(key=year, reverse=True)
years=['']+sorted({year(p) for p in papers if year(p)>2024},reverse=True)+[2024]
year_buttons=''.join(f'<button type="button" data-year="{y}" aria-pressed="{str(not y).lower()}">{y or "All years"}{" &amp; Earlier" if y==2024 else ""}</button>' for y in years)
bio='<details><summary>Team</summary>'
for section in ('Postdoctoral researchers','Students','Alumni'):
    bio+='<h3>'+esc(section)+'</h3><ul>'+''.join('<li>'+esc(line)+'</li>' for line in profile[section])+'</ul>'
bio+='</details>'
page=read('template.html').replace('%%BUTTONS%%',buttons).replace('%%YEARS%%',year_buttons).replace('%%PAPERS%%','\n'.join(map(row,papers))).replace('%%PROFILE%%',bio)
photo=root/'Picture1.png'
src='data:image/png;base64,'+base64.b64encode(photo.read_bytes()).decode() if photo.exists() else 'Picture1.png'
page=page.replace('%%PHOTO%%',src)
(root/'index.html').write_text(page,encoding='utf-8')
print(len(papers),'publications')

