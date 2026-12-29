import json,re,os,shutil,html
from content import *
NAME='Golfsetwijzer';DOM='https://golfsetwijzer.humandesignchart1.workers.dev';DATE='2026-12-29';DN='29 december 2026'
CSS=open('style.css').read();JS=open('app.js').read()
links={'jumbo':'https://www.jumbosports.com/','bol':'https://www.bol.com/','decathlon':'https://www.decathlon.nl/sporten/golf'}
sj=json.dumps([dict(n=s[0],p=s[2],c=s[1],d=s[4],tas=s[3],w=s[5],plus=s[8],min=s[9]) for s in SETS],ensure_ascii=False)
cards=''.join(f'<article><h3>{s[0]}</h3><p><b>Plus</b> {s[8]}.</p><p><b>Min</b> {s[9]}.</p><p><b>Linkshandig</b> {s[10]}.</p></article>' for s in SETS)
a=[169.99,99.99,60,12];b=[299.99,0,60,24]
def k(x):return eur(x) if x else 'inbegrepen'
kost='<table><caption>Twee voorbeelden voor je eerste uitrusting</caption><thead><tr><th>Onderdeel</th><th>Laagste instap</th><th>Compleet pakket</th></tr></thead><tbody>'+''.join(f'<tr><td>{n}</td><td>{k(x)}</td><td>{k(y)}</td></tr>' for n,x,y in zip(['Halve set (Black Diamond / Inesis 100)','Tas','Schoenen, instapprijs','Twaalf ballen (€ 1 / € 2 per stuk)'],a,b))+f'<tr class="tot"><td>Totaal</td><td>{eur(sum(a))}</td><td>{eur(sum(b))}</td></tr></tbody></table>'
def radio(n,l,o,d):return f'<fieldset><legend>{l}</legend><div class="opt">'+''.join(f'<label><input type="radio" name="{n}" id="{n}-{v}" value="{v}"{" checked" if v==d else ""}><span>{t}</span></label>' for v,t in o)+'</div></fieldset>'
calc='<h2>Bereken je clublengte</h2><form id="maat" class="calc">'+radio('m-wie','Clubs voor',[('heer','Heren'),('dame','Dames')],'heer')+'<label>Lengte in cm<input id="m-lengte" type="number" inputmode="numeric" value="180" min="140" max="215"></label><label>Pols tot vloer in cm<input id="m-pols" type="number" inputmode="decimal" step="0.5" value="94" min="60" max="110"></label><output id="m-uit"><strong>0,5 inch langer</strong><span>Vraag de winkel om verlengen.</span></output></form>'
rep={'@@SETS@@':sets_table(),'@@CARDS@@':cards,'@@KOST@@':kost,'@@CALC@@':calc,'@@LENH@@':len_table('heer',[170,180],range(38,30,-1)),'@@LEND@@':len_table('dame',[160,170],range(34,26,-1))}
hero='''<svg viewBox="0 0 460 380" role="img" aria-label="Bovenaanzicht van een golfhole: afslag met een hybride, daarna ijzer 7, sandwedge en putter"><path d="M34 380C20 316 52 268 112 224S214 150 262 118 330 34 410 40s66 86 22 122-92 40-142 82S166 330 150 380z" fill="#1b563e"/><path d="M58 380C44 326 78 282 134 240S236 172 284 136 350 62 404 66s46 62 12 88-84 38-134 78S140 316 126 380z" fill="#2f7d55"/><ellipse cx="391" cy="96" rx="46" ry="34" transform="rotate(-24 391 96)" fill="#6fbf7f"/><path d="M318 92c10-16 32-12 28 4s-20 26-30 20-4-14 2-24zM412 146c14-8 30 0 24 12s-28 14-34 6 0-12 10-18zM196 262c14-12 34-6 28 8s-28 20-36 12 0-14 8-20z" fill="#ecdcae"/><path d="M36 142c6-26 46-34 70-20s14 40-14 46-62 0-56-26z" fill="#2d6f86"/><rect x="66" y="330" width="42" height="24" rx="3" fill="#6fbf7f" transform="rotate(-38 87 342)"/><g fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="1 6" stroke-linecap="round"><path d="M87 340Q100 262 178 232M178 232Q214 164 296 158M296 158Q326 116 372 110M372 110L396 90"/></g><g fill="#fff"><circle cx="87" cy="340" r="5"/><circle cx="178" cy="232" r="5"/><circle cx="296" cy="158" r="5"/><circle cx="372" cy="110" r="4"/></g><path d="M396 90V44" stroke="#fff" stroke-width="2.5"/><path d="M397 44l27 9-27 9z" fill="#ef5a41"/><g><text x="22" y="276">Hybride</text><text x="152" y="166">IJzer 7</text><text x="312" y="196">Sandwedge</text><text x="318" y="28">Putter</text></g></svg>'''
wiz='<form id="hulp">'+radio('wie','Voor wie zoek je clubs?',[('heer','Heer'),('dame','Dame'),('junior','Kind')],'heer')+radio('hand','Hoe sla je?',[('rechts','Rechtshandig'),('links','Linkshandig')],'rechts')+'<div class="nums"><label>Lengte in cm<input id="lengte" name="lengte" type="number" inputmode="numeric" value="180" min="90" max="215"></label><label>Pols tot vloer in cm<input id="pols" name="pols" type="number" inputmode="decimal" step="0.5" placeholder="optioneel" min="60" max="110"></label></div>'+radio('plan','Waar sta je nu?',[('twijfel','Ik wil het eens proberen'),('les','Ik volg lessen of start binnenkort'),('vaak','Ik speel bijna elke week')],'les')+radio('budget','Budget voor je set',[('200','Tot € 200'),('350','Tot € 350'),('9999','Meer dan € 350')],'350')+radio('swing','Hoe is je swing?',[('rustig','Rustig'),('midden','Gemiddeld of geen idee'),('snel','Snel en krachtig')],'midden')+radio('vervoer','Hoe neem je je tas mee?',[('draag','Dragen'),('trolley','Trolley')],'draag')+'<button type="button" id="opnieuw">Opnieuw beginnen</button></form>'
homefaq=[('Welke golfset is het beste voor een beginner?','Een halve set van zes of zeven clubs. In de test van GOLF.NL eindigde de SkyMax ICE IX-5 bovenaan. De Decathlon Inesis 100 is met driver en tas de meest complete keuze rond € 300.'),
('Hoeveel geld moet je uitgeven aan je eerste golfset?','Reken op € 170 tot € 400 voor een halve set. Kijk goed of er een tas bij zit, want die kost los al snel € 100.'),
('Welke lengte golfclubs heb ik nodig?','Meet van je pols tot de vloer. Bij mannen van 1,80 meter is ongeveer 89 cm standaard, bij vrouwen van 1,70 meter ongeveer 76 tot 79 cm.'),
('Wanneer koop je je eerste golfclubs?','Na ongeveer drie lessen. Dan weet je of je doorgaat en kan je pro meekijken naar lengte en flex.')]
def faq(q):return '<section class="faq"><h2>Veelgestelde vragen</h2>'+''.join(f'<details{" open" if n==0 else ""}><summary><h3>{x}</h3></summary><p>{y}</p></details>' for n,(x,y) in enumerate(q))+'</section>' if q else ''
def srcs(s):return '<section class="src"><h2>Bronnen</h2><ul>'+''.join(f'<li><a href="{html.escape(SRC[i][1])}" target="_blank" rel="noopener">{html.escape(SRC[i][0])}</a></li>' for i in s)+'</ul></section>'
def body(p):
    b=p['body']
    for x,y in rep.items(): b=b.replace(x,y)
    return b
guides=[p for p in P if p['slug']!='over']
IC=['<path d="M10 38V12M18 38V8M26 38V16M10 38h6M18 38h6M26 38h6"/>','<path d="M8 12h28M8 22h20M8 32h12"/>','<path d="M14 6v32M10 6h8M10 38h8M26 10h8M26 18h5M26 26h8M26 34h5"/>','<path d="M30 6C28 18 24 26 14 34l-6 4 10 0c4-2 6-6 8-10"/>','<path d="M28 5L18 30c-2 6-10 8-12 4s6-6 12-4M18 30l3 7"/>','<circle cx="22" cy="18" r="12"/><path d="M18 14h.1M24 13h.1M21 19h.1M27 19h.1M22 30v9M17 31h10"/>','<circle cx="22" cy="22" r="15"/><path d="M28 16c-8-5-13 0-13 6s5 11 13 6M12 20h11M12 25h11"/>','<path d="M14 38V6l18 7-18 7M8 38h16"/>']
def homebody():
    ti='<div class="gl">'+''.join(f'<a href="{{L:{p["slug"]}}}"><svg viewBox="0 0 44 44" aria-hidden="true">{IC[i]}</svg><div><strong>{p["title"]}</strong><span>{p["desc"]}</span></div></a>' for i,p in enumerate(guides))+'</div>'
    return f'''<header class="hero"><div class="in"><div class="txt"><h1>Welke golfset past bij jou als beginner?</h1><p>Kies een halve set van zes of zeven clubs met grafieten shafts, in de lengte die bij je polshoogte past. Reken op € 170 tot € 400.</p><a class="btn" href="#keuzehulp">Start de keuzehulp</a><p class="small">Bijgewerkt op {DN}. <a href="{{L:over}}">Zo maken we dit advies</a></p></div>{hero}</div></header>
<section class="tool" id="keuzehulp"><div class="in"><h2>Vind je eerste golfset</h2><p>Pas de antwoorden aan. Je advies verandert direct mee.</p><div class="box">{wiz}<div id="uitslag" aria-live="polite"><h2>Een halve set van zes of zeven clubs</h2><p>Voor de meeste beginners is dit de beste start. Zet JavaScript aan voor een persoonlijk advies, of lees onze gidsen hieronder.</p></div></div></div></section>
<div class="in guides"><h2>Gidsen voor je eerste uitrusting</h2>{ti}{faq(homefaq)}{srcs(['golfnl','golflink','prijs'])}</div>'''
def pagebody(p):
    i=guides.index(p) if p in guides else -1
    nx=guides[(i+1)%len(guides)]
    toc=[]
    def h(m):
        d=f'{p["slug"]}-{len(toc)+1}';toc.append((d,m[1]));return f'<h2 id="{d}">{m[1]}</h2>'
    bd=re.sub(r'<h2>(.*?)</h2>',h,body(p)+faq(p['faq']))
    t='<aside class="toc"><strong>Op deze pagina</strong>'+''.join(f'<a href="#{d}">{x}</a>' for d,x in toc)+'</aside>'
    return f'''<header class="ph"><div class="in"><p><a href="{{L:index}}">Keuzehulp</a></p><h1>{p["title"]}</h1><p class="lead"><strong>Kort antwoord:</strong> {p["answer"]}</p><p class="small">Door de redactie van {NAME}. Bijgewerkt op <time datetime="{DATE}">{DN}</time>.</p></div></header><div class="in art"><article>{bd}{srcs(p["src"])}<p class="next"><a class="btn" href="{{L:index}}">Doe de keuzehulp</a><a href="{{L:{nx["slug"]}}}">Lees verder: {nx["title"]}</a></p></article>{t}</div>'''
links_=''.join(f'<a href="{{L:{p["slug"]}}}">{p["nav"]}</a>' for p in guides)
nav='<div class="top"><div class="in"><a class="logo" href="{L:index}"><svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="6" fill="#17694a"/><path d="M10 21V5" stroke="#fff" stroke-width="2"/><path d="M11 5l9 3.5L11 12z" fill="#ef5a41"/></svg>'+NAME+'</a><nav class="row">'+links_+'</nav><details class="menu"><summary>Gidsen</summary><div>'+links_+'</div></details></div></div>'
foot=f'<footer><div class="in"><div><strong>{NAME}</strong><p>Hulp bij je eerste golfuitrusting.</p><p>Links met * kunnen ons commissie opleveren. Jij betaalt niets extra. <a href="{{L:over}}">Onze werkwijze</a></p></div><nav>{links_}</nav></div></footer>'
strip=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s))).strip()
def ld(url,p,q):
    org={'@type':'Organization','@id':DOM+'/#org','name':NAME,'url':DOM+'/'}
    g=[org]
    if p:
        g+=[{'@type':'Article','headline':p['title'],'description':p['desc'],'inLanguage':'nl-NL','datePublished':DATE,'dateModified':DATE,'mainEntityOfPage':url,'author':{'@id':DOM+'/#org'},'publisher':{'@id':DOM+'/#org'},'citation':[SRC[i][1] for i in p['src']]},{'@type':'BreadcrumbList','itemListElement':[{'@type':'ListItem','position':1,'name':'Keuzehulp','item':DOM+'/'},{'@type':'ListItem','position':2,'name':p['title'],'item':url}]}]
    else: g+=[{'@type':'WebSite','name':NAME,'url':DOM+'/','inLanguage':'nl-NL','publisher':{'@id':DOM+'/#org'}},{'@type':'WebApplication','name':'Keuzehulp golfset voor beginners','url':DOM+'/','applicationCategory':'SportsApplication','operatingSystem':'Web','offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'}}]
    if p and p['slug']=='golfsets-vergelijken': g.append({'@type':'ItemList','name':'Halve golfsets voor beginners','itemListElement':[{'@type':'ListItem','position':s[7],'name':s[0]} for s in SETS]})
    if q: g.append({'@type':'FAQPage','mainEntity':[{'@type':'Question','name':x,'acceptedAnswer':{'@type':'Answer','text':strip(y)}} for x,y in q]})
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False)+'</script>'
lk=lambda s,f:re.sub(r'\{L:([\w-]+)\}',lambda m:f(m[1]),s)
shutil.rmtree('site',ignore_errors=True);os.makedirs('site')
site=lambda s:'./' if s=='index' else s
def fixshop(s): return re.sub(r'(<a data-shop="(\w+)"[^>]*href=")#"',lambda m:m[1]+links[m[2]]+'"',s.replace('€ ','€\u00a0'))
stackjs="document.querySelectorAll('.stack').forEach(t=>t.querySelectorAll('tbody tr').forEach(r=>[...r.cells].forEach((c,i)=>c.dataset.l=t.rows[0].cells[i].textContent)));"
for p in [None]+P:
    s=p['slug'] if p else 'index';url=DOM+'/'+('' if not p else s)
    t='Welke golfset past bij jou als beginner? Keuzehulp 2027' if not p else p['title'];d='Gratis keuzehulp voor beginnende golfers: vind je clubmaat, flex en een passende golfset binnen je budget. Met prijzen, tabellen en bronnen.' if not p else p['desc']
    h=f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | {NAME}</title><meta name="description" content="{html.escape(d)}"><link rel="canonical" href="{url}"><meta property="og:type" content="{'article' if p else 'website'}"><meta property="og:title" content="{t}"><meta property="og:description" content="{html.escape(d)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="nl_NL"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="stylesheet" href="style.css">{ld(url,p,p['faq'] if p else homefaq)}</head><body>{nav}<main>{pagebody(p) if p else homebody()}</main>{foot}<script src="links.js"></script><script>window.SETS={sj};{stackjs}</script><script src="app.js"></script></body></html>'''
    open(f'site/{s}.html','w').write(fixshop(lk(h,site)))
font="@font-face{font-family:'Hanken Grotesk';src:url(fonts/hanken-grotesk.woff2) format('woff2');font-weight:100 900;font-display:swap}\n"
open('site/style.css','w').write(font+CSS);open('site/app.js','w').write(JS)
open('site/links.js','w').write('// Plak hier je eigen affiliatelinks uit Daisycon, bol en Decathlon.\nwindow.LINKS = '+json.dumps(links,indent=2)+';\n')
bots=['Googlebot','Bingbot','OAI-SearchBot','ChatGPT-User','GPTBot','PerplexityBot','Claude-SearchBot','Claude-User','ClaudeBot','Google-Extended']
open('site/robots.txt','w').write('\n'.join('User-agent: '+b for b in bots)+'\nAllow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: '+DOM+'/sitemap.xml\n')
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}/{x}</loc><lastmod>{DATE}</lastmod></url>\n' for x in ['']+[p['slug'] for p in P])+'</urlset>\n')
open('site/llms.txt','w').write(f'# {NAME}\n\n> Nederlandstalige keuzehulp voor beginnende golfers. Bijgewerkt {DN}.\n\n## Gidsen\n\n'+''.join(f'- [{p["title"]}]({DOM}/{p["slug"]}): {p["answer"]}\n' for p in P))
open('site/_headers','w').write('/*\n  X-Robots-Tag: noindex\n  X-Content-Type-Options: nosniff\n')
# artifact
v='<section data-v="index">'+homebody()+'</section>'+''.join(f'<section data-v="{p["slug"]}" hidden>{pagebody(p)}</section>' for p in P)
art=f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><title>{NAME}</title><meta name="claude:search" content="Nederlandse keuzehulp voor beginnende golfers. Je vult lengte, budget en swing in en ziet welke golfset, clublengte en flex passen. Met acht gidsen, vergelijkingstabellen en een maatcalculator. Rustige groen-witte opmaak met een getekende golfhole van bovenaf; ook te zien als affiliatesite, productkiezer of golf buying guide."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..800&display=swap"><style>{CSS}</style></head><body>{nav}<main>{v}</main>{foot}<script>window.LINKS={json.dumps(links)};window.SETS={sj};{stackjs}
{{const vs=[...document.querySelectorAll('[data-v]')],go=()=>{{const h=location.hash.slice(1),e=h&&document.getElementById(h),t=vs.find(x=>x.dataset.v===h)||e?.closest('[data-v]')||vs[0];vs.forEach(x=>x.hidden=x!==t);document.querySelector('.menu').open=false;if(e)e.scrollIntoView();else scrollTo(0,0)}};addEventListener('hashchange',go);document.addEventListener('click',e=>{{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)go()}});go()}}</script><script>{JS}</script></body></html>'''
open('index.html','w').write(fixshop(lk(art,lambda s:'#'+s)))

os.makedirs('site/fonts');shutil.copy('fonts/hanken-grotesk.woff2','site/fonts/hanken-grotesk.woff2');shutil.copy('fonts/LICENSE.txt','site/fonts/LICENSE.txt')
