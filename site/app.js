{const $=i=>document.getElementById(i),KEY='golfsetwijzer';
const L=window.LINKS||{};document.querySelectorAll('a[data-shop]').forEach(a=>{const u=L[a.dataset.shop];if(u)a.href=u});
function adj(sex,h,w){const H=h/2.54;let W=Math.round(w/2.54);const m=sex!=='dame';W=m?Math.max(30,Math.min(39,W)):Math.max(26,Math.min(35,W));
const t=m?{39:[67,1.75,1.5],38:[67,1.5,1],37:[69,1,.5],36:[69,.5,.25],35:[69,.25,0],34:[69,0,-.25],33:[69,-.25,-.5],32:[69,-.5,-.75],31:[69,-.75,-1],30:[69,-1.25,-1.25]}:{35:[62,1.75,1.25],34:[58,1.25,1],33:[70,.75,.5],32:[64,.5,.25],31:[64,.25,0],30:[72,0,-.25],29:[60,-.25,-.5],28:[64,-.5,-.75],27:[60,-1,-1.25],26:[60,-1.25,-1.5]};
const [b,l,u]=t[W];return H<b?l:u}
const nl=x=>String(Math.abs(x)).replace('.',','),eur=x=>'€\u00a0'+x.toFixed(2).replace('.',',');
function lenText(sex,h,w){if(!(h>=140&&h<=215))return['Vul je lengte in','Een lengte tussen 140 en 215 cm.'];
if(!w)return['Begin met standaardlengte','Meet nog je pols tot de vloer voor een preciezer advies.'];
if(!(w>=60&&w<=110))return['Controleer je meting','Pols tot vloer ligt meestal tussen 65 en 100 cm.'];
const a=adj(sex,h,w),s=a>0?'langer':'korter';
if(Math.abs(a)<=.25)return['Standaardlengte',a?`De tabel zegt ${nl(a)} inch ${s}. Dat verschil is te klein om iets voor te betalen.`:'Je maten vallen precies in de standaard.'];
if(Math.abs(a)<1)return[`${nl(a)} inch ${s}`,`Vraag de winkel om ${a>0?'verlengen':'inkorten'}.`];
return[`${nl(a)} inch ${s}`,a>0?'Zoek een set in +1 inch of laat je meten.':'Laat je meten door een clubfitter.']}
const v=n=>document.querySelector(`input[name=${n}]:checked`)?.value;
if($('hulp')){const f=$('hulp'),S=window.SETS;
try{const o=JSON.parse(localStorage[KEY]||'{}');for(const k in o){const r=[...f.querySelectorAll(`[name=${k}]`)];if(r[0]?.type==='radio')r.forEach(x=>x.checked=x.value===o[k]);else if(r[0])r[0].value=o[k]}}catch(e){}
const shop={jumbo:'Jumbo Sports',bol:'bol',decathlon:'Decathlon'};
const draw=()=>{const wie=v('wie'),plan=v('plan'),max=+v('budget'),sw=v('swing'),h=+$('lengte').value,w=+$('pols').value,links=v('hand')==='links',draag=v('vervoer')==='draag';
try{localStorage[KEY]=JSON.stringify(Object.fromEntries(new FormData(f)))}catch(e){}
const row=(t,b,s)=>`<div><dt>${t}</dt><dd><strong>${b}</strong><span>${s}</span></dd></div>`;
let head,rows,list='';
if(wie==='junior'){head='Een juniorset op leeftijd en lengte';
rows=row('Type','Juniorset','Geen ingekorte clubs voor volwassenen: die zijn te zwaar en te stijf.')+row('Prijs','€ 104,99 tot € 149,99','Inesis bij Decathlon, van 5 tot en met 13 jaar, gezien op 28 december 2026.')+row('Tip','Koop niet op de groei','Te lange clubs maken het leren juist moeilijker.')
}else{const vaak=plan==='vaak';
head=plan==='twijfel'?'Leen eerst clubs, koop daarna een halve set':vaak?'Een hele set, het liefst na een meting':'Een halve set van zes of zeven clubs';
const lt=lenText(wie,h,w),fx={rustig:wie==='dame'?['Grafiet, ladies','Licht en buigzaam, past bij een rustige swing.']:['Grafiet, senior','Past bij een rustige swing. Zegt niets over je leeftijd.'],midden:wie==='dame'?['Grafiet, ladies of senior','Laat je swingsnelheid meten om te kiezen.']:['Grafiet, regular','Voor de meeste mannen een veilig begin.'],snel:['Regular of stiff','Laat je snelheid meten; vanaf ongeveer 97 mph is stiff logisch.']}[sw];
rows=row('Type set',plan==='twijfel'?'Nog niet kopen':vaak?'10 tot 14 clubs':'6 of 7 clubs',plan==='twijfel'?'Neem eerst een paar lessen. Hieronder zie je alvast wat past.':vaak?'De sets hieronder zijn halve sets. Vul ze aan of vraag naar de volledige versie.':'Genoeg voor lessen, baanpermissie en je eerste seizoen.')+row('Lengte',...lt)+row('Shaft en flex',...fx)+row('Tas',draag?'Draagtas met standaard':'Cartbag',draag?'Licht en staat zelf overeind.':'Meer vakken, stevig op een trolley.');
if(links)rows+=row('Linkshandig','Minder keuze','Inesis is er linkshandig. Black Diamond heeft zes clubs voor heren en tien voor dames. Vraag de rest na.');
const m=S.filter(s=>s.p<=max);
list='<h3>Dit past binnen je budget</h3><ul class="picks">'+m.map(s=>`<li><div><strong>${s.n}</strong><span class="spec">${s.c} clubs, ${s.d==='ja'?'met':'zonder'} driver, ${s.tas==='ja'?'met':'zonder'} tas</span><span>${s.plus}. Let op: ${s.min[0].toLowerCase()+s.min.slice(1)}.</span></div><div class="pr"><b>${eur(s.p)}</b>${s.w?`<a data-shop="${s.w}" target="_blank" rel="sponsored nofollow noopener" href="${L[s.w]||'#'}">${shop[s.w]}*</a>`:'<span>via golfwinkel</span>'}</div></li>`).join('')+'</ul><p class="small">Volgorde volgens de test van GOLF.NL. * Mogelijk commissie voor ons, geen extra kosten voor jou.</p>'}
$('uitslag').innerHTML=`<h2>${head}</h2><dl>${rows}</dl>${list}`};
f.addEventListener('input',draw);f.addEventListener('submit',e=>e.preventDefault());$('opnieuw').onclick=()=>{f.reset();draw()};draw()}
if($('maat')){const d=()=>{const [a,b]=lenText(v('m-wie'),+$('m-lengte').value,+$('m-pols').value);$('m-uit').innerHTML=`<strong>${a}</strong><span>${b}</span>`};$('maat').addEventListener('input',d);$('maat').addEventListener('submit',e=>e.preventDefault());d()}

if($('kostcalc')){const n=i=>Math.max(0,+$('kc-'+i).value||0),d=()=>{const u=n('set')+n('tas')+n('schoen'),s=n('bal')*n('balp')+n('les')+n('ronde')*n('fee');$('kc-uit').innerHTML=`<strong>${eur(u+s)}</strong><span>in je eerste jaar: ${eur(u)} aan uitrusting en ${eur(s)} aan ballen, lessen en rondes.</span>`};$('kostcalc').addEventListener('input',d);$('kostcalc').addEventListener('submit',e=>e.preventDefault());d()}
const FLEX={rustig:'senior of ladies',midden:'regular',snel:'stiff'};
const TOOL={
bal(g){const goed=g('niveau')==='goed',start=g('niveau')==='start',sp=g('speed'),v=+g('verlies'),r=+g('rondes'),tour=goed&&sp==='snel'&&v<6,mid=!start&&!tour&&v<6;
const p=tour?[4,5]:mid?[2.5,4]:[1,2],n=v*r;
return[tour?'Een tourbal met urethaan buitenlaag':mid?'Een middenklasser met urethaan buitenlaag':'Een zachte tweelaagse bal',[
['Constructie',tour?'3 tot 5 lagen, urethaan':mid?'3 lagen, urethaan':'2 lagen, ionomeer',tour||mid?'Meer spin rond de green, slijt sneller.':'Slijtvast, recht en voordelig.'],
['Compressie',sp==='rustig'?'Laag, 35 tot 70':sp==='midden'?'Laag tot gemiddeld, 50 tot 80':'Hoog, 90 tot 110','Een vuistregel, geen harde grens.'],
['Ballen per jaar',`Ongeveer ${n}`,`${v===1?'1 bal':v+' ballen'} per ronde, ${r} rondes.`],
['Kosten per jaar',`€ ${Math.round(n*p[0])} tot € ${Math.round(n*p[1])}`,`Bij onze schatting van € ${nl(p[0])} tot € ${nl(p[1])} per bal.`]],
tour?[['Titleist Pro V1','Tourbal'],['TaylorMade TP5','Tourbal']]:mid?[['TaylorMade Tour Response','Urethaan, compressie rond 70'],['Srixon Q-Star Tour','Urethaan, compressie rond 70']]:[['Srixon Soft Feel','Zacht'],['Callaway Supersoft','Zacht'],['Wilson Duo','Zacht']],!start&&v>=6?'Je verliest veel ballen. Daarom raden we een goedkopere bal aan, ook al kun je een betere aan.':'']},
schoen(g){const jaar=g('seizoen')==='jaar',sp=g('baan')==='heuvel'||g('speed')==='snel',b=+g('budget');const m=[];
if(!jaar&&!sp){m.push(['Decathlon Inesis WW500','Licht zomermodel, niet waterdicht',52.99,'decathlon'],['adidas Retrocross 25','Spikeless, niet waterdicht',65.99])}
if(jaar&&!sp){if(b>=130)m.push(['adidas S2G 26 Leather','Spikeless, waterdicht',130]);m.push(['Skechers Go Golf Drive 6','Spikeless, waterdicht',0,'jumbo'])}
if(sp&&b>130)m.push(['Under Armour Drive Pro Clone','Spikes, waterdicht',0,'jumbo'],['FootJoy Premiere Series','Spikes, klassiek model',0]);
return[(jaar?'Waterdichte ':'Lichte ')+(sp?'schoenen met soft spikes':'spikeless schoenen'),[
['Zool',sp?'Soft spikes':'Spikeless',sp?'De meeste grip op nat gras, hellingen en bij een harde swing.':'Licht, en ook buiten de baan te dragen.'],
['Waterdicht',jaar?'Ja':'Niet nodig',jaar?'Let op garantie op de waterdichtheid.':'In de zomer telt ventilatie zwaarder. Vroeg in de ochtend is gras wel nat.'],
['Pasvorm','Duimbreedte ruimte','Je hiel mag niet slippen.'],
['Budget',b<100&&jaar?'Krap':'Past',b<100&&jaar?'Waterdichte schoenen kosten vaak € 80 of meer. Kijk naar modellen van vorig jaar.':'Er is genoeg keuze in deze prijsklasse.']],m.filter(x=>x[2]<=b),m.length?'':'Vraag in de winkel naar een model met verwisselbare soft spikes binnen je budget.']},
tas(g){const v=g('vervoer'),rug=g('rug')==='ja',nat=g('weer')==='ja',half=g('clubs')==='half',cart=v==='trolley'||(v==='draag'&&rug);const m=[];
if(cart)m.push(['Wilson Feather Cartbag 2026','Cartbag, licht voor zijn soort',169.95]);else{m.push(['Decathlon Inesis ultralicht','Standbag, 14 clubs',52.99,'decathlon']);if(nat)m.unshift(['Big Max Aqua 7H','Waterdichte draagtas',194.53]);if(half&&!nat&&v==='draag')m.push(['Titleist Carry Bag','Draagtas zonder pootjes',129.99])}
return[cart?'Een cartbag op een trolley':'Een lichte standbag',[
['Type',cart?'Cartbag':'Standbag',cart?'Alle vakken zijn bereikbaar op je trolley.':'Pootjes en dubbele draagriemen.'],
['Gewicht leeg',cart?'2,5 tot 4 kg':'2 tot 3 kg',cart?'Je tilt hem alleen in en uit de auto.':'Kies zo licht mogelijk als je zelf draagt.'],
['Clubvakken',half?'4 tot 6':'6 tot 14',half?'Ruim genoeg voor een halve set.':'Veertien vakken is overzichtelijk, niet verplicht.'],
['Regen',nat?'Echt waterdicht':'Waterafstotend',nat?'Let op dichte naden en ritsen.':'Met een regenhoes kom je ver.'],
['Trolley',cart?'Ja':v==='beide'?'Optioneel':'Niet nodig',cart&&rug?'Bespaart je rug en schouders. Bij klachten: overleg met je arts of fysiotherapeut.':cart?'Begin met een duwtrolley.':'Test of je standbag op een trolley past.']],m,'']},
driver(g){const start=g('niveau')==='start',s=+g('mph'),f=g('fout');let l=s===0||s===80?'12° of meer':s===90?'10,5° tot 12°':s===100?'9° tot 10,5°':'8° tot 9°';
return[start?'Wacht nog met een driver':`Een driver met ${l}`,[
['Loft',l,s===0?'Veilig startpunt zolang je je snelheid niet kent.':f==='laag'?'Blijft je bal te laag, kies dan de hoogste waarde.':'Richtlijn van Callaway.'],
['Flex',s===80?'Senior of ladies':s===100?'Stiff':s===110?'Extra stiff':'Regular','Fabrikanten meten flex niet allemaal gelijk.'],
['Clubhoofd','Groot, tot 460 cc','Vergeeft missers het best.'],
['Extra',f==='slice'?'Draw-bias':f==='laag'?'Verstelbare loft':'Niets bijzonders',f==='slice'?'Helpt tegen een bal die naar rechts buigt (rechtshandig).':f==='laag'?'Dan kun je later nog bijstellen.':'Houd het simpel.']],[],start?'Sla voorlopig af met een hybride of fairwaywood. De waarden hierboven kun je gebruiken als je later een driver koopt.':'Laat je snelheid meten in een golfwinkel voordat je koopt.']},
putter(g){const s=g('slag'),w=+$('putter-pols').value,ok=w>=60&&w<=110,len=ok?Math.round((w/2.54-2)*2)/2:0,boog=s==='boog';
return[boog?'Een putter met toe hang':'Een face-balanced mallet',[
['Lengte',ok?`Ongeveer ${nl(len)} inch`:'Controleer je meting',ok?'Je polshoogte min 2 inch, de richtlijn van Callaway.':'Vul een waarde tussen 60 en 110 cm in.'],
['Balans',boog?'Toe hang':'Face-balanced',boog?'Draait mee met je boogje.':s==='nee'?'Een veilige keuze zolang je je slag niet kent.':'Blijft makkelijker recht.'],
['Vorm',boog&&g('mis')==='afstand'?'Blade':boog?'Compacte mallet of blade':'Mallet',g('mis')==='richting'?'Kies er een met een duidelijke richtlijn.':'Let op een gewicht waarmee je de afstand goed aanvoelt.'],
['Test','Vijf putts van drie meter','Vergelijk drie putters en kies de meest constante.']],[],s==='nee'?'Zo ontdek je je slag: leg twee clubs evenwijdig op de grond en putt ertussen. Blijft je putter recht, of draait hij naar binnen?':'']},
meter(g){const b=+g('budget'),vlag=g('wat')==='vlag',wed=g('wed')==='ja',app=b===0||(!vlag&&b<=130);
const m=[['Decathlon Inesis laser','Zonder slope',99.99,'decathlon'],['TecTecTec VPRO500','Met slope',119.99],['TecTecTec KLYR','Met slope, magnetisch',199.99]];
return[app?'Begin met een gratis golf-app':vlag?'Een laser':'Een golfhorloge met gps',[
['Meet',app||!vlag?'Afstand tot de green':'Afstand tot de vlag',app||!vlag?'Begin, midden en eind.':'Richten, drukken, aflezen.'],
['Nauwkeurigheid',app||!vlag?'Enkele meters':'Ongeveer 1 meter',app||!vlag?'Hangt af van het gps-signaal.':'Je hebt wel vrij zicht nodig.'],
['Slope',wed?'Uit of niet aanwezig':'Mag, handig op heuvels',wed?'In wedstrijden en qualifying rondes mag je geen hoogteverschil meten.':'Zet het uit zodra je een ronde speelt die meetelt.'],
['Let op',app?'Batterij van je telefoon':vlag?'Trilling bij de vlag':'Banen in het geheugen',app?'Neem een powerbank mee.':vlag?'Dan weet je dat je niet de bomen erachter meet.':'Controleer of jouw baan erin staat.']],!app&&vlag?m.filter(x=>x[2]<=b).sort((x,y)=>wed?0:y[2]-x[2]):[],app&&b>0?'Voor een goed golfhorloge is dit budget krap. Een app doet hetzelfde.':'']}
};
const SHOP={jumbo:'Jumbo Sports',bol:'bol',decathlon:'Decathlon'};
document.querySelectorAll('.kform').forEach(f=>{const id=f.dataset.tool,key='golfkeuze-'+id,g=n=>f.querySelector(`input[name=${id}-${n}]:checked`)?.value;
try{const o=JSON.parse(localStorage[key]||'{}');for(const k in o)f.querySelectorAll(`[name="${k}"]`).forEach(x=>{if(x.type==='radio')x.checked=x.value===o[k];else x.value=o[k]})}catch(e){}
const d=()=>{try{localStorage[key]=JSON.stringify(Object.fromEntries(new FormData(f)))}catch(e){}
const [h,r,m,t]=TOOL[id](g);
$('u-'+id).innerHTML=`<h2>${h}</h2><dl>${r.map(x=>`<div><dt>${x[0]}</dt><dd><strong>${x[1]}</strong><span>${x[2]}</span></dd></div>`).join('')}</dl>${t?`<p class="tip">${t}</p>`:''}${m.length?`<h3>Voorbeelden die passen</h3><ul class="picks">${m.map(x=>`<li><div><strong>${x[0]}</strong><span class="spec">${x[1]}</span></div><div class="pr">${x[2]?`<b>${eur(x[2])}</b>`:'<span>prijs in de winkel</span>'}${x[3]?`<a data-shop="${x[3]}" target="_blank" rel="sponsored nofollow noopener" href="${L[x[3]]||'#'}">${SHOP[x[3]]}*</a>`:''}</div></li>`).join('')}</ul><p class="small">Voorbeelden, geen testwinnaars. Prijzen veranderen. * Mogelijk commissie voor ons, geen extra kosten voor jou.</p>`:''}`};
f.addEventListener('input',d);f.addEventListener('submit',e=>e.preventDefault());f.querySelector('.opnieuw').onclick=()=>{f.reset();d()};d()});
}
