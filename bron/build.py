import json,re,os,shutil,html
from content2 import *
NAME='Golfkeuze';DOM='https://golfkeuze.nl';DATE='2026-12-29';DN='29 december 2026'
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
('Welke golfballen moet ik kopen als beginner?','Zachte tweelaagse ballen met een ionomeer buitenlaag, van € 1 tot € 2 per stuk. Duurdere urethaan ballen geven meer spin, maar dat merk je pas als je de bal vaak goed raakt.'),
('Welke golfschoenen heb ik nodig in Nederland?','Waterdichte schoenen als je het hele jaar speelt. Op een vlakke baan is spikeless meestal genoeg. Op drassige of heuvelachtige banen geven spikes meer grip.'),
('Wat kost het om te beginnen met golf?','Een startuitrusting kost ongeveer € 340 tot € 385. Dat is een halve set, een tas, instapschoenen en twaalf ballen. Lessen en greenfees komen erbij.')]
def faq(q):return '<section class="faq"><h2>Veelgestelde vragen</h2>'+''.join(f'<details{" open" if n==0 else ""}><summary><h3>{x}</h3></summary><p>{y}</p></details>' for n,(x,y) in enumerate(q))+'</section>' if q else ''
def srcs(s):return '' if not s else '<section class="src"><h2>Bronnen</h2><ul>'+''.join(f'<li><a href="{html.escape(SRC[i][1])}" target="_blank" rel="noopener">{html.escape(SRC[i][0])}</a></li>' for i in s)+'</ul></section>'
def body(p):
    b=p['body']
    for x,y in rep.items(): b=b.replace(x,y)
    return b
guides=[p for p in P if p['soort']=='gids' and p['slug']!='over']
TP={t['id']:t for t in TOOLS};PG={p['slug']:p for p in P}
def form(t):
    f=''
    for n,l,o,d in t['q']:
        i=t['id']+'-'+n.replace('num:','')
        f+=f'<div class="nums one"><label>{l}<input id="{i}" name="{i}" type="number" inputmode="decimal" step="0.5" min="{o[0]}" max="{o[1]}" value="{o[2]}"></label></div>' if n[:4]=='num:' else radio(i,l,o,d)
    return f'<form class="kform" id="k-{t["id"]}" data-tool="{t["id"]}">{f}<button type="button" class="opnieuw">Opnieuw beginnen</button></form><div class="kuit" id="u-{t["id"]}" aria-live="polite"><h2>Jouw advies</h2><p>Zet JavaScript aan voor een persoonlijk advies, of gebruik de snelkeuze-tabel hieronder.</p></div>'
def toolbox(i): return '<section class="tool"><div class="in"><div class="box">'+(wiz+'<div id="uitslag" aria-live="polite"><h2>Een halve set van zes of zeven clubs</h2><p>Voor de meeste beginners is dit de beste start.</p></div>' if i=='set' else form(TP[i]))+'</div></div></section>'
def kn(i,l,v,mx):return f'<label>{l}<input id="kc-{i}" type="number" inputmode="decimal" min="0" max="{mx}" value="{v}"></label>'
rep['@@KCALC@@']='<form id="kostcalc" class="calc">'+kn('set','Golfset in €',170,9999)+kn('tas','Tas in €',100,2000)+kn('schoen','Schoenen in €',60,1000)+kn('bal','Ballen per jaar',24,500)+kn('balp','Prijs per bal in €',1.5,20)+kn('les','Lessen in €',200,5000)+kn('ronde','Rondes per jaar',10,300)+kn('fee','Greenfee per ronde in €',35,500)+'<output id="kc-uit"></output></form><p class="small">De bedragen voor lessen en greenfee zijn voorbeelden. Vul de prijzen van jouw baan in.</p>'
ICG='<svg viewBox="0 0 44 44" aria-hidden="true">%s</svg>'
def gl(ps): return '<div class="gl">'+''.join(f'<a href="{{L:{p["slug"]}}}"><div><strong>{p["title"]}</strong><span>{p["desc"]}</span></div></a>' for p in ps)+'</div>'
MAAT=dict(slug='maat-golfclubs',nav='Clubmaat',kort='Bereken je clublengte vanaf je pols tot de vloer.',ic='<path d="M14 6v32M10 6h8M10 38h8M26 10h8M26 18h5M26 26h8M26 34h5"/>')
GR=[('Beginnen met golf',['handicap-54','kosten-golf-beginnen','eerste-keer-golfbaan','golfregels-voor-beginners','golfbegrippen']),('Clubs',['halve-of-hele-golfset','golfsets-vergelijken','welke-clubs','shaft-en-flex','afstanden-per-club']),('Ballen, schoenen en tas',['ballen-schoenen-tas','golfbal-compressie','spikes-of-spikeless'])]
def homebody():
    ti='<div class="cards">'+''.join(f'<a href="{{L:{t["slug"]}}}">{ICG%t["ic"]}<strong>{t["nav"]}</strong><span>{t["kort"]}</span></a>' for t in TOOLS+[MAAT])+'</div>'
    gr=''.join(f'<h3 class="gh">{n}</h3>{gl([PG[s] for s in ss])}' for n,ss in GR)
    return f'''<header class="hero"><div class="in"><div class="txt"><h1>Welke golfspullen passen bij jou?</h1><p>Beantwoord een paar vragen en zie welke golfset, bal, schoenen of tas je nodig hebt. En wat je gerust kunt overslaan.</p><a class="btn" href="#keuzehulpen">Kies een keuzehulp</a><p class="small">Bijgewerkt op {DN}. <a href="{{L:over}}">Zo maken we dit advies</a></p></div>{hero}</div></header>
<section class="tool" id="keuzehulpen"><div class="in"><h2>Waar zoek je hulp bij?</h2><p>Begin je net? Start dan met de golfset.</p>{ti}</div></section>
<div class="in guides" id="gidsen"><h2>Gidsen</h2>{gr}{faq(homefaq)}{srcs(['golfnl','decabal','spikes','belv'])}</div>'''
def pagebody(p):
    tl=p['soort']=='tool';t=TP[p['tool']]
    toc=[]
    def h(m):
        d=f'{p["slug"]}-{len(toc)+1}';toc.append((d,m[1]));return f'<h2 id="{d}">{m[1]}</h2>'
    bd=re.sub(r'<h2>(.*?)</h2>',h,body(p)+faq(p['faq']))
    info=p['soort']=='info'
    tc='<aside class="toc"><strong>Op deze pagina</strong>'+''.join(f'<a href="#{d}">{x}</a>' for d,x in toc)+'</aside>'
    if tl: more=[q for q in guides if q['tool']==p['tool']] or [PG['welke-clubs'],PG['afstanden-per-club']]
    else:
        g=next((ss for n,ss in GR if p['slug'] in ss),GR[0][1]);k=g.index(p['slug']) if p['slug'] in g else -1
        more=[PG[g[(k+j)%len(g)]] for j in (1,2)]
    if tl and p['tool']=='set': more=[PG['maat-golfclubs'],PG['golfsets-vergelijken']]
    if tl and p['tool']=='tas': more=[PG['ballen-schoenen-tas'],PG['halve-of-hele-golfset']]
    if tl and p['tool']=='putter': more=[PG['welke-clubs'],PG['golfbegrippen']]
    crumb='<a href="{L:index}">Home</a> <span aria-hidden="true">/</span> '+(p['nav'] if info else '<a href="{H:keuzehulpen}">Keuzehulpen</a>' if tl else '<a href="{H:gidsen}">Gidsen</a>')
    cta='' if tl or info else f'<p class="next"><a class="btn" href="{{L:{t["slug"]}}}">Doe de keuzehulp: {t["nav"].lower()}</a></p>'
    return f'''<header class="ph"><div class="in"><p>{crumb}</p><h1>{p["title"]}</h1><p class="lead">{"" if info else "<strong>Kort antwoord:</strong> "}{p["answer"]}</p><p class="small">{"" if info else f"Door de redactie van {NAME}. "}Bijgewerkt op <time datetime="{DATE}">{DN}</time>.</p></div></header>{toolbox(p['tool']) if tl else ''}<div class="in art"><article>{bd}{srcs(p["src"])}{cta}{"" if info else f"""<section class="more"><h2>Lees verder</h2>{gl(more[:2])}</section>"""}</article>{tc}</div>'''
links_=''.join(f'<a href="{{L:{t["slug"]}}}">{t["nav"]}</a>' for t in TOOLS)+'<a href="{H:gidsen}">Gidsen</a>'
nav='<div class="top"><div class="in"><a class="logo" href="{L:index}"><svg viewBox="0 0 26 26" aria-hidden="true"><rect width="26" height="26" rx="6" fill="#17694a"/><path d="M10 21V5" stroke="#fff" stroke-width="2"/><path d="M11 5l9 3.5L11 12z" fill="#ef5a41"/></svg>'+NAME+'</a><nav class="row">'+links_+'</nav><details class="menu"><summary>Menu</summary><div>'+links_+'</div></details></div></div>'
flinks=''.join(f'<a href="{{L:{p["slug"]}}}">{p["nav"]}</a>' for p in guides)
foot=f'<footer><div class="in"><div><strong>{NAME}</strong><p>Hulp bij het kiezen van golfspullen.</p><p>Links met * kunnen ons commissie opleveren. Jij betaalt niets extra. </p><p><a href="{{L:over}}">Werkwijze</a> &nbsp; <a href="{{L:contact}}">Contact</a> &nbsp; <a href="{{L:privacy}}">Privacy</a></p><p>NOLA Digital, KvK 42159359</p></div><nav>{links_}{flinks}</nav></div></footer>'
strip=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>','',s))).strip()
def steps(p):
    m=re.search(r'<h2>(Hoe meet je[^<]*|Hoe test je[^<]*|In welke stappen[^<]*|Hoe verloopt[^<]*)</h2>\s*(?:<p>.*?</p>\s*)?<ol[^>]*>(.*?)</ol>',p['body'],re.S)
    return (strip(m[1]),[strip(x) for x in re.findall(r'<li>(.*?)</li>',m[2],re.S)]) if m else None
def ld(url,p,q):
    O={'@id':DOM+'/#org'};W={'@id':DOM+'/#website'};pid=url+'#webpage';img={'@type':'ImageObject','url':DOM+'/deelbeeld.png','width':1200,'height':630}
    g=[{'@type':'Organization','@id':DOM+'/#org','name':NAME,'url':DOM+'/','logo':{'@type':'ImageObject','url':DOM+'/logo.png','width':512,'height':512},'publishingPrinciples':DOM+'/over','parentOrganization':{'@type':'Organization','name':'NOLA Digital','identifier':{'@type':'PropertyValue','propertyID':'KvK','value':'42159359'},'address':{'@type':'PostalAddress','addressLocality':'Heeze','addressCountry':'NL'}},'contactPoint':{'@type':'ContactPoint','contactType':'customer support','email':MAIL,'availableLanguage':'nl'}},
       {'@type':'WebSite','@id':DOM+'/#website','name':NAME,'url':DOM+'/','inLanguage':'nl-NL','publisher':O}]
    if not p:
        g+=[{'@type':'CollectionPage','@id':pid,'url':url,'name':'Golfspullen kiezen','inLanguage':'nl-NL','isPartOf':W,'about':{'@type':'Thing','name':'Golfuitrusting'},'primaryImageOfPage':img,'dateModified':DATE,'mainEntity':{'@id':DOM+'/#keuzehulpen'}},
            {'@type':'ItemList','@id':DOM+'/#keuzehulpen','name':'Keuzehulpen voor golfspullen','numberOfItems':len(TOOLS),'itemListElement':[{'@type':'ListItem','position':i+1,'name':x['nav'],'url':DOM+'/'+x['slug']} for i,x in enumerate(TOOLS)]}]
    else:
        tl=p['soort']=='tool'
        g+=[{'@type':{'over':'AboutPage','contact':'ContactPage'}.get(p['slug'],'WebPage'),'@id':pid,'url':url,'name':p['title'],'description':p['desc'],'inLanguage':'nl-NL','isPartOf':W,'breadcrumb':{'@id':url+'#breadcrumb'},'dateModified':DATE,'primaryImageOfPage':img},
            {'@type':'BreadcrumbList','@id':url+'#breadcrumb','itemListElement':[{'@type':'ListItem','position':1,'name':'Home','item':DOM+'/'},{'@type':'ListItem','position':2,'name':p['title'],'item':url}]}]
        if p['slug']!='over' and p['soort']!='info': g.append({'@type':'Article','@id':url+'#article','headline':p['title'],'description':p['desc'],'abstract':p['answer'],'articleSection':'Keuzehulpen' if tl else 'Gidsen','inLanguage':'nl-NL','datePublished':DATE,'dateModified':DATE,'mainEntityOfPage':{'@id':pid},'image':img,'author':O,'publisher':O,'isAccessibleForFree':True,'citation':[{'@type':'CreativeWork','name':SRC[i][0],'url':SRC[i][1]} for i in p['src']]})
        if tl: g.append({'@type':'WebApplication','@id':url+'#keuzehulp','name':'Keuzehulp '+p['nav'].lower(),'url':url,'applicationCategory':'UtilitiesApplication','operatingSystem':'Web','browserRequirements':'JavaScript','inLanguage':'nl-NL','publisher':O,'offers':{'@type':'Offer','price':'0','priceCurrency':'EUR'}})
        if p['slug'] in('golfsets-vergelijken','golfset-kiezen'): g.append({'@type':'ItemList','name':'Halve golfsets voor beginners, volgorde volgens GOLF.NL','itemListOrder':'https://schema.org/ItemListOrderAscending','numberOfItems':len(SETS),'itemListElement':[{'@type':'ListItem','position':s[7],'name':s[0]} for s in SETS]})
        h=steps(p)
        if h: g.append({'@type':'HowTo','name':h[0],'inLanguage':'nl-NL','step':[{'@type':'HowToStep','position':i+1,'text':x} for i,x in enumerate(h[1])]})
        dt=re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>',p['body'])
        if dt: g.append({'@type':'DefinedTermSet','@id':url+'#begrippen','name':p['title'],'inLanguage':'nl-NL','hasDefinedTerm':[{'@type':'DefinedTerm','name':strip(a),'description':strip(c),'inDefinedTermSet':{'@id':url+'#begrippen'}} for a,c in dt]})
    if q: g.append({'@type':'FAQPage','@id':url+'#faq','isPartOf':{'@id':pid},'inLanguage':'nl-NL','mainEntity':[{'@type':'Question','name':x,'acceptedAnswer':{'@type':'Answer','text':strip(y)}} for x,y in q]})
    return '<script type="application/ld+json">'+json.dumps({'@context':'https://schema.org','@graph':g},ensure_ascii=False).replace('</','<\\/')+'</script>'
lk=lambda s,f:re.sub(r'\{L:([\w-]+)\}',lambda m:f(m[1]),re.sub(r'\{H:([\w-]+)\}',lambda m:f('#'+m[1]),s))
shutil.rmtree('site',ignore_errors=True);os.makedirs('site')
site=lambda s:'./' if s=='index' else './'+s if s[0]=='#' else s
def fixshop(s): return re.sub(r'(<a data-shop="(\w+)"[^>]*href=")#"',lambda m:m[1]+links[m[2]]+'"',s.replace('€ ','€\u00a0'))
stackjs="document.querySelectorAll('.stack').forEach(t=>t.querySelectorAll('tbody tr').forEach(r=>[...r.cells].forEach((c,i)=>c.dataset.l=t.rows[0].cells[i].textContent)));"
for p in [None]+P:
    s=p['slug'] if p else 'index';url=DOM+'/'+('' if not p else s)
    t='Golfspullen kiezen: keuzehulp voor set, bal, schoenen en meer' if not p else p['title'];d='Gratis keuzehulpen voor golfers: vind de golfset, bal, schoenen, tas, driver, putter of afstandsmeter die bij je past. Met tabellen, prijzen en bronnen.' if not p else p['desc']
    h=f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t} | {NAME}</title><meta name="description" content="{html.escape(d)}"><link rel="canonical" href="{url}"><meta property="og:type" content="{'article' if p else 'website'}"><meta property="og:title" content="{t}"><meta property="og:description" content="{html.escape(d)}"><meta property="og:url" content="{url}"><meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="{NAME}"><meta property="og:image" content="{DOM}/deelbeeld.png"><meta name="twitter:card" content="summary_large_image"><link rel="icon" type="image/png" href="logo.png"><meta name="robots" content="index,follow,max-snippet:-1,max-image-preview:large"><link rel="stylesheet" href="style.css">{ld(url,p,p['faq'] if p else homefaq)}</head><body>{nav}<main>{pagebody(p) if p else homebody()}</main>{foot}<script src="links.js"></script><script>window.SETS={sj};{stackjs}</script><script src="app.js"></script></body></html>'''
    open(f'site/{s}.html','w').write(fixshop(lk(h,site)))
font="@font-face{font-family:'Hanken Grotesk';src:url(fonts/hanken-grotesk.woff2) format('woff2');font-weight:100 900;font-display:swap}\n"
open('site/style.css','w').write(font+CSS);open('site/app.js','w').write(JS)
open('site/links.js','w').write('// Plak hier je eigen affiliatelinks uit Daisycon, bol en Decathlon.\nwindow.LINKS = '+json.dumps(links,indent=2)+';\n')
bots=['Googlebot','Bingbot','OAI-SearchBot','ChatGPT-User','GPTBot','PerplexityBot','Claude-SearchBot','Claude-User','ClaudeBot','Google-Extended']
open('site/robots.txt','w').write('\n'.join('User-agent: '+b for b in bots)+'\nAllow: /\n\nUser-agent: *\nAllow: /\n\nSitemap: '+DOM+'/sitemap.xml\n')
open('site/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{DOM}/{x}</loc><lastmod>{DATE}</lastmod></url>\n' for x in ['']+[p['slug'] for p in P])+'</urlset>\n')
open('site/llms.txt','w').write(f'# {NAME}\n\n> Nederlandstalige keuzehulpen en gidsen voor golfspullen. Bijgewerkt {DN}.\n'+''.join(f'\n## {n}\n\n'+''.join(f'- [{p["title"]}]({DOM}/{p["slug"]}): {p["answer"]}\n' for p in P if p['soort']==s) for n,s in (('Keuzehulpen','tool'),('Gidsen','gids'))))
open('site/_headers','w').write('/*\n  X-Robots-Tag: noindex\n  X-Content-Type-Options: nosniff\n')
# artifact
v='<section data-v="index">'+homebody()+'</section>'+''.join(f'<section data-v="{p["slug"]}" hidden>{pagebody(p)}</section>' for p in P)
art=f'''<!DOCTYPE html>
<html lang="nl"><head><meta charset="utf-8"><title>{NAME}</title><meta name="claude:search" content="Nederlandse website met zeven keuzehulpen voor golfspullen: set, bal, schoenen, tas, driver, putter en afstandsmeter. Je beantwoordt vragen en krijgt direct advies. Met gidsen, tabellen en calculators voor maat en kosten. Rustige groen-witte opmaak met een getekende golfhole van bovenaf; ook te zien als affiliatesite, productkiezer of golf buying guide."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400..800&display=swap"><style>{CSS}</style></head><body>{nav}<main>{v}</main>{foot}<script>window.LINKS={json.dumps(links)};window.SETS={sj};{stackjs}
{{const vs=[...document.querySelectorAll('[data-v]')],go=()=>{{const h=location.hash.slice(1),e=h&&document.getElementById(h),t=vs.find(x=>x.dataset.v===h)||e?.closest('[data-v]')||vs[0];vs.forEach(x=>x.hidden=x!==t);document.querySelector('.menu').open=false;if(e)e.scrollIntoView();else scrollTo(0,0)}};addEventListener('hashchange',go);document.addEventListener('click',e=>{{const a=e.target.closest('a[href^="#"]');if(a&&a.hash===location.hash)go()}});go()}}</script><script>{JS}</script></body></html>'''
open('index.html','w').write(fixshop(lk(art,lambda s:'#'+s.lstrip('#'))))

os.makedirs('site/fonts');shutil.copy('fonts/hanken-grotesk.woff2','site/fonts/hanken-grotesk.woff2');shutil.copy('fonts/LICENSE.txt','site/fonts/LICENSE.txt')
for f in ('logo.png','deelbeeld.png'): shutil.copy('beeld/'+f,'site/'+f)
