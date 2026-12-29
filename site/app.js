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
}
