# Inhoud van alle pagina's. {L:slug} wordt een interne link.
SRC={
'golfnl':('GOLF.NL: test van startersets (20 juni 2026)','https://www.golf.nl/beginnen-met-golf/wat-heb-je-nodig/review-test-goedkope-golfclubs-voor-beginners'),
'randa':('The R&A: Rule 4, The Player’s Equipment','https://www.randa.org/rog/the-rules-of-golf/rule-4'),
'golflink':('GolfLink: Golf Club Length Chart','https://golflink.com/equipment/measure-golf-clubs-women'),
'deca':('Decathlon: Hoe kies ik een golfclub?','https://www.decathlon.nl/landing/inesis-guide-club-500/_/R-a-inesis-guide-club-500'),
'decabal':('Decathlon: Golfballen','https://www.decathlon.nl/sporten/golf/golfballen?from=80'),
'mgs':('MyGolfSpy: Driver Shaft Flex Chart','https://mygolfspy.com/news-opinion/instruction/golf-driver-shaft-flex-chart-find-the-right-flex-for-your-swing-speed/'),
'golfcom':('GOLF.com: Shaft flex by swing speed','https://golf.com/instruction/shaft-flex-you-should-play-based-on-swing-speed/'),
'ngf':('NGF: voorwaarden Golfstart-platform (februari 2026)','https://www.ngf.nl/-/media/pdfs/ngf/golfstart/nieuwe-voorwaarden-deelnemers-golfstartplatform-versie-februari-2026'),
'anwb':('ANWB Golf','https://www.anwb.nl/eropuit/golf'),
'green':('Greeninside: NGF-cijfers 2025 (6 mei 2026)','https://greeninside.eu/article/53978/leeg.asp'),
'prijs':('Beginnenmetgolf.nl: prijsoverzicht golfsets (28 december 2026)','https://beginnenmetgolf.nl/golfsets/'),
'belv':('Golf du Belvédère: kosten om te beginnen (2026)','https://www.golfdubelvedere.fr/nl/golf-beginnen-3/kosten-om-golf-te-beginnen'),
}
# naam, clubs, prijs, tas, driver, winkel, gezien, plek in test GOLF.NL, plus, min, linkshandig
SETS=[
('SkyMax ICE IX-5, halve set',6,349.95,'ja','nee',None,'juni 2026',1,'Beste kwaliteit van de test, gelijkmatige shafts','Geen driver; getest in 2020','navragen'),
('Wilson Profile, halve set',6,399.99,'ja','nee',None,'juni 2026',2,'Goed gebouwd; damesset ideaal voor beginners','Driver in de herenlijn heeft weinig loft (10°)','navragen'),
('Decathlon Inesis 100, halve set',6,299.99,'ja','ja','decathlon','juni 2026',3,'Compleet met driver en tas, veel waar voor je geld','Dunne grips','ja'),
('SkyMax S1, halve set',7,174.99,'nee','nee','bol','28 december 2026',4,'Laagste prijs per club in dit overzicht','Zeer buigzame shafts, minder stabiel','navragen'),
('Black Diamond, halve set',6,169.99,'nee','ja','jumbo','28 december 2026',5,'Laagste instapprijs; ook in +1 inch','Stijve stalen ijzers naast een slappe driver; getest in 2020','heren: ja'),
]
def eur(x): return '€\u00a0'+f'{x+1e-6:.2f}'.replace('.',',')
def sets_table():
    r=''
    for s in SETS:
        shop=f'<a data-shop="{s[5]}" rel="sponsored nofollow noopener" target="_blank" href="#">{dict(jumbo="Jumbo Sports",bol="bol",decathlon="Decathlon")[s[5]]}*</a>' if s[5] else 'golfwinkel'
        r+=f'<tr><td><strong>{s[0]}</strong></td><td>{s[7]}e</td><td>{s[1]}</td><td>{eur(s[2])}</td><td>{eur(s[2]/s[1])}</td><td>{s[3]}</td><td>{s[4]}</td><td>{s[6]}</td><td>{shop}</td></tr>'
    return '<table class="stack"><caption>Vijf halve golfsets voor beginners. Volgorde volgens de test van GOLF.NL.</caption><thead><tr><th>Set</th><th>Test</th><th>Clubs</th><th>Prijs</th><th>Per club</th><th>Tas</th><th>Driver</th><th>Prijs gezien</th><th>Winkel</th></tr></thead><tbody>'+r+'</tbody></table><p class="small">* Voor deze links kunnen we commissie krijgen. Jij betaalt niets extra. Prijzen veranderen; de winkel is leidend. Bij sets met tas is die in de prijs per club meegerekend.</p>'
def adj(sex,h,w):
    H=h/2.54; W=round(w/2.54)
    if sex=='heer':
        W=max(30,min(39,W))
        t={39:(67,1.75,1.5),38:(67,1.5,1),37:(69,1,.5),36:(69,.5,.25),35:(69,.25,0),34:(69,0,-.25),33:(69,-.25,-.5),32:(69,-.5,-.75),31:(69,-.75,-1),30:(69,-1.25,-1.25)}
    else:
        W=max(26,min(35,W))
        t={35:(62,1.75,1.25),34:(58,1.25,1),33:(70,.75,.5),32:(64,.5,.25),31:(64,.25,0),30:(72,0,-.25),29:(60,-.25,-.5),28:(64,-.5,-.75),27:(60,-1,-1.25),26:(60,-1.25,-1.5)}
    b,lo,hi=t[W]; return lo if H<b else hi
def fmt(a): return 'standaard' if a==0 else ('+' if a>0 else '−')+f'{abs(a):g}'.replace('.',',')+' inch'
def len_table(sex,hs,rng):
    r=''.join(f'<tr><td>{f"{w*2.54:.1f}".replace(".",",")} cm</td>'+''.join(f'<td>{fmt(adj(sex,h,w*2.54))}</td>' for h in hs)+'</tr>' for w in rng)
    return f'<table><caption>{"Herenclubs" if sex=="heer" else "Damesclubs"}: aanpassing ten opzichte van de standaardlengte</caption><thead><tr><th>Pols tot vloer</th>'+''.join(f'<th>Bij {str(h/100).ljust(4,"0").replace(".",",")} m</th>' for h in hs)+'</tr></thead><tbody>'+r+'</tbody></table>'

P=[]
def page(**k): P.append(k)

page(slug='halve-of-hele-golfset',nav='Halve of hele set',title='Halve of hele golfset: wat koop je als beginner?',
desc='Een halve set van zes of zeven clubs is genoeg voor je eerste seizoen. Lees wanneer een hele set wel slim is, met prijzen en clubs per set.',
answer='Koop als beginner een halve golfset van zes of zeven clubs. GOLF.NL raadt dat ook aan na een test van vijf startersets. Je leert sneller met weinig clubs, je tas blijft licht en je betaalt vanaf ongeveer € 170. Een hele set is pas logisch als je al regelmatig speelt en weet dat je doorgaat.',
body='''<h2>Wat is het verschil tussen een halve en een hele golfset?</h2>
<table><caption>Halve en hele set naast elkaar</caption><thead><tr><th></th><th>Halve set</th><th>Hele set</th></tr></thead><tbody>
<tr><td>Aantal clubs</td><td>6 of 7</td><td>10 tot 14</td></tr>
<tr><td>Prijs</td><td>ongeveer € 170 tot € 400</td><td>vanaf ongeveer € 255</td></tr>
<tr><td>Past bij</td><td>lessen, baanpermissie, eerste rondes</td><td>wie vaker speelt en afstanden kent</td></tr>
<tr><td>Nadeel</td><td>gaten in je afstanden</td><td>zwaarder, meer keuzestress</td></tr></tbody></table>
<p>Meer dan 14 clubs mag je in een ronde niet meenemen. Dat staat in golfregel 4.1b van The R&amp;A. Een minimum is er niet: met zes clubs speel je gewoon volgens de regels.</p>
<h2>Welke clubs horen in een halve set?</h2>
<p>Een bruikbare halve set heeft in elk geval een club voor de afslag, twee of drie ijzers, een sandwedge en een putter. Zo stellen drie merken hem samen:</p>
<ul><li><strong>Decathlon Inesis 100:</strong> driver, hybride 4, ijzer 7, ijzer 9, sandwedge, putter.</li>
<li><strong>SkyMax ICE IX-5:</strong> fairwaywood (3 voor heren, 5 voor dames), ijzers 5, 7 en 9, sandwedge, putter.</li>
<li><strong>SkyMax S1:</strong> fairwaywood 3, ijzers 5, 7 en 9, pitching wedge, sandwedge, putter.</li></ul>
<h2>Wanneer is een hele set wél slim?</h2>
<p>Kies een hele set als je minstens elke week speelt, je handicap 54 al hebt of het prijsverschil klein is. De Black Diamond van Jumbo Sports kostte op 28 december 2026 € 169,99 met zes clubs en € 279,99 met tien. Dat is per club vrijwel gelijk: ongeveer € 28.</p>
<p>Eerlijk is eerlijk: niet iedereen is het eens. Volgens GOLF.NL vindt Jumbo dat een beginner juist wel een volle set nodig heeft. Wij volgen het advies van GOLF.NL, omdat je de ontbrekende clubs later altijd nog kunt kopen.</p>
<h2>Kun je een halve set later aanvullen?</h2>
<p>Dat verschilt per merk. Bij SkyMax, Wilson en Decathlon zijn clubs volgens GOLF.NL los bij te bestellen, bij Black Diamond niet. Wil je stap voor stap uitbreiden, let daar dan op voordat je koopt.</p>''',
faq=[('Hoeveel clubs heb je minimaal nodig om te golfen?','Er is geen minimum in de golfregels. In de praktijk kom je met zes clubs een heel eind: een houten club of hybride, drie ijzers, een sandwedge en een putter.'),
('Is een tweedehands golfset een goed idee?','Ja, als de lengte klopt en de grips niet glad of hard zijn. Reken nieuwe grips mee in de prijs. Koop geen set die is ingekort voor iemand anders zonder je eigen maat te kennen.'),
('Mag je met een halve set wedstrijden spelen?','Ja. De regels stellen alleen een maximum van 14 clubs, geen minimum.')],
src=['golfnl','randa','prijs'])

page(slug='golfsets-vergelijken',nav='Sets vergelijken',title='Golfsets voor beginners vergelijken',
desc='Vijf halve golfsets voor beginners vergeleken op testresultaat, prijs per club, tas en driver. Met prijzen en peildatum.',
answer='De SkyMax ICE IX-5 (€ 349,95) kwam als beste uit de startersettest van GOLF.NL. Wil je een driver én een tas in één koop, dan is de Decathlon Inesis 100 (€ 299,99) de meest complete keuze. De laagste instapprijs heeft de Black Diamond van Jumbo Sports: € 169,99, zonder tas.',
body='''<h2>Welke golfset voor beginners is de beste?</h2>@@SETS@@
<h2>Wat zijn de plus- en minpunten per set?</h2><div class="sets">@@CARDS@@</div>
<h2>Hoe lees je deze vergelijking?</h2>
<p>De volgorde komt van GOLF.NL. Clubfitter Theo Erben mat daar onder meer shafts, loft en lie. De SkyMax ICE IX-5 en de Black Diamond zijn in 2020 getest; latere uitvoeringen kunnen afwijken. Wij hebben de sets niet zelf geslagen. Wel hebben we de prijs per club uitgerekend en erbij gezet of je nog een tas moet kopen.</p>
<p><strong>Let op de tas.</strong> GOLF.NL noemt € 99,99 voor een losse tas bij de Black Diamond. De goedkoopste set komt daarmee op € 269,98. Het verschil met de Inesis 100, waar een tas bij zit, is dan nog maar € 30,01.</p>
<h2>Zijn deze sets er ook linkshandig?</h2>
<p>De Inesis is linkshandig verkrijgbaar. Van de Black Diamond met zes clubs vonden we een linkshandige herenversie, en van de versie met tien clubs een linkshandige damesversie. Vraag het bij de andere sets na voordat je bestelt.</p>
<h2>Zijn er golfsets voor kinderen?</h2>
<p>Ja. Koop een juniorset op lengte en leeftijd en geen ingekorte clubs voor volwassenen, want die zijn te zwaar en te stijf.</p>
<table><caption>Prijzen van Inesis-kindersets bij Decathlon, gezien op 28 december 2026</caption><thead><tr><th>Leeftijd</th><th>Prijs</th></tr></thead><tbody><tr><td>2 tot 4 jaar</td><td>€ 52,99</td></tr><tr><td>5 tot 7 jaar</td><td>€ 104,99</td></tr><tr><td>8 tot 10 jaar</td><td>€ 149,99</td></tr><tr><td>11 tot 13 jaar</td><td>€ 149,99</td></tr></tbody></table>''',
faq=[('Wat is de goedkoopste golfset voor beginners?','In ons overzicht is dat de Black Diamond met zes clubs van Jumbo Sports: € 169,99 op 28 december 2026. Een tas koop je er los bij.'),
('Welke golfset is het beste voor dames?','GOLF.NL noemt de damesset van Wilson Profile ideaal voor beginners. In de herenlijn heeft de driver met 10 graden weinig loft, wat starten lastiger maakt.'),
('Is een dure golfset beter voor een beginner?','Tot op zekere hoogte. De twee hoogst geplaatste sets in de test kostten € 349,95 en € 399,99, maar de nummer drie kostte € 299,99 inclusief tas. Boven dat bedrag kun je je geld als beginner vaak beter aan lessen besteden.')],
src=['golfnl','prijs'])

page(slug='maat-golfclubs',nav='Jouw maat',title='Welke maat golfclubs heb je nodig?',
desc='Meet de afstand van je pols tot de vloer en lees af of je standaard, langere of kortere golfclubs nodig hebt. Met calculator en tabellen in centimeters.',
answer='Je clublengte hangt vooral af van de afstand tussen je pols en de vloer, niet alleen van je lengte. Een man van 1,80 meter met een polshoogte rond 89 cm speelt met standaardlengte. Bij 94 cm is een halve inch langer een goed startpunt. Voor een vrouw van 1,70 meter is ongeveer 76 tot 79 cm standaard.',
body='''<h2>Hoe meet je de afstand van pols tot vloer?</h2>
<ol><li>Trek vlakke schoenen aan en ga rechtop staan op een harde vloer.</li><li>Laat je armen ontspannen langs je lichaam hangen.</li><li>Laat iemand meten van de plooi tussen je hand en je pols recht naar de vloer.</li><li>Meet twee keer, en meet beide kanten. Neem het gemiddelde.</li></ol>
@@CALC@@
<h2>Welke lengte hoort bij welke maat?</h2>
<div class="two">@@LENH@@@@LEND@@</div>
<p class="small">Bron: lengtetabel van GolfLink, door ons omgerekend van inches naar centimeters. Eén inch is 2,54 cm.</p>
<h2>Wat doe je met een halve inch verschil?</h2>
<p>Bij een kwart inch koop je gewoon standaard; dat voel je als beginner nauwelijks. Vanaf een halve inch is het de moeite waard om een winkel te vragen om verlengen of inkorten. Kom je op één inch of meer, kies dan een set die langer geleverd wordt of laat je meten door een clubfitter. Van de Black Diamond en de SkyMax S1 vonden we uitvoeringen in +1 inch.</p>
<h2>Waarom zijn te lange clubs een probleem?</h2>
<p>Een langere shaft kan meer snelheid geven, maar maakt het moeilijker om de bal midden op het blad te raken. Als beginner win je meer met goed raakcontact dan met een paar meter extra lengte. Twijfel je tussen twee maten, neem dan de kortere.</p>''',
faq=[('Hoe lang moeten golfclubs zijn bij 1,80 meter?','Meestal standaardlengte, zolang je pols ongeveer 89 cm boven de vloer hangt. Rond 94 cm is een halve inch langer passend, rond 84 cm een halve inch korter.'),
('Kan een lange vrouw met herenclubs spelen?','Soms. Een standaard damesdriver is ongeveer 44 inch en een herendriver ongeveer 45,5 inch. GolfLink raadt vrouwen boven ongeveer 1,75 meter aan een clubfitter te bezoeken. Let ook op gewicht en flex.'),
('Is een clubfitting nodig als beginner?','Niet bij een instapset met een standaardmaat. Je swing verandert nog snel. Een fitting loont zodra je swing stabieler is of als je duidelijk van de standaardmaat afwijkt.')],
src=['golflink','deca','prijs'])

page(slug='shaft-en-flex',nav='Shaft en flex',title='Staal of grafiet, en welke flex past bij jou?',
desc='Grafiet is lichter en vergevingsgezinder, staal zwaarder. Lees welke shaft en flex passen bij jouw swingsnelheid, met tabel in mph en km/u.',
answer='Kies als beginner grafieten shafts: ze zijn lichter en vergevingsgezinder dan staal. De flex hangt af van je swingsnelheid met de driver. Regular past bij ongeveer 84 tot 96 mph (135 tot 154 km/u), senior bij 72 tot 83 mph en ladies onder 72 mph. Ken je je snelheid niet, dan is regular voor de meeste mannen een veilig begin.',
body='''<h2>Wat is het verschil tussen staal en grafiet?</h2>
<table><caption>Shaftmateriaal voor beginners</caption><thead><tr><th></th><th>Grafiet</th><th>Staal</th></tr></thead><tbody><tr><td>Gewicht</td><td>lichter</td><td>zwaarder</td></tr><tr><td>Vergevingsgezind</td><td>meer</td><td>minder</td></tr><tr><td>Past bij</td><td>rustige swing, beginners</td><td>snelle swing, meer controle</td></tr></tbody></table>
<p>Dit gaat vooral over je ijzers. Drivers, fairwaywoods en hybrides hebben volgens Decathlon altijd grafiet, wedges en putters staal.</p>
<h2>Welke flex hoort bij welke swingsnelheid?</h2>
<table><caption>Flex per swingsnelheid met de driver</caption><thead><tr><th>Flex</th><th>Letter</th><th>mph</th><th>km/u</th></tr></thead><tbody>
<tr><td>Ladies</td><td>L</td><td>onder 72</td><td>onder 116</td></tr><tr><td>Senior</td><td>A</td><td>72–83</td><td>116–134</td></tr><tr><td>Regular</td><td>R</td><td>84–96</td><td>135–154</td></tr><tr><td>Stiff</td><td>S</td><td>97–104</td><td>156–167</td></tr><tr><td>Extra stiff</td><td>X</td><td>105 en hoger</td><td>169 en hoger</td></tr></tbody></table>
<p>Fabrikanten gebruiken geen vaste norm: de ene regular is stijver dan de andere. Zie de tabel dus als startpunt.</p>
<h2>Hoe kom je achter je swingsnelheid?</h2>
<p>Vraag je golfpro of een golfwinkel om een meting met een launch monitor. Dat duurt een paar slagen. Meet de snelheid van het clubhoofd, niet die van de bal, want de balsnelheid ligt hoger.</p>
<h2>Wat gaat er mis met de verkeerde flex?</h2>
<p>Een te stijve shaft is volgens MyGolfSpy een van de meest gemaakte materiaalfouten. Let ook op verschillen binnen één set. Bij de Black Diamond vond GOLF.NL stijve stalen ijzers naast een heel buigzame driver, en dat maakt het lastiger om één ritme te leren.</p>''',
faq=[('Is senior flex alleen voor ouderen?','Nee. Senior flex heeft niets met leeftijd te maken, alleen met een rustigere swingsnelheid: ongeveer 72 tot 83 mph.'),
('Moet een vrouw altijd ladies flex kiezen?','Nee. Ladies flex past bij een snelheid onder ongeveer 72 mph. Sla je harder, dan is senior of regular beter.'),
('Kun je flex later aanpassen?','Ja, door de shaft te laten vervangen. Bij een goedkope instapset is dat zelden de moeite waard; dan kun je beter overstappen op een gefitte set.')],
src=['mgs','golfcom','deca','golfnl'])

page(slug='welke-clubs',nav='Welke club waarvoor',title='Welke golfclub gebruik je waarvoor?',
desc='Van driver tot putter: wat elke golfclub doet, wanneer je hem gebruikt en welke je als beginner echt nodig hebt.',
answer='Met een driver of fairwaywood sla je af, met ijzers speel je richting de green, met een wedge sla je korte hoge ballen en met de putter rol je de bal in de hole. Hoe hoger het nummer op de club, hoe hoger en korter de bal vliegt. Als beginner leer je het meest met ijzer 7, een sandwedge en een putter.',
body='''<h2>Wat doet elke golfclub?</h2>
<table class="stack"><caption>Clubs van lang naar kort</caption><thead><tr><th>Club</th><th>Loft</th><th>Gebruik</th><th>Nodig als beginner?</th></tr></thead><tbody>
<tr><td><strong>Driver</strong></td><td>8° tot 13°</td><td>afslag op lange holes</td><td>kan later; kies minstens 10,5°</td></tr>
<tr><td><strong>Fairwaywood</strong></td><td>13° tot 27°</td><td>afslag en lange slag vanaf de fairway</td><td>handig als je geen driver hebt</td></tr>
<tr><td><strong>Hybride</strong></td><td>rond 22° tot 24° voor een 4</td><td>vervangt lange ijzers, ook uit de rough</td><td>ja, makkelijker dan ijzer 4 of 5</td></tr>
<tr><td><strong>IJzer 5 tot 9</strong></td><td>loopt op per nummer</td><td>slagen richting de green</td><td>ja, 7 en 9 zijn genoeg</td></tr>
<tr><td><strong>Pitching wedge</strong></td><td>steiler dan ijzer 9</td><td>korte aanval op de green</td><td>handig, niet verplicht</td></tr>
<tr><td><strong>Sandwedge</strong></td><td>rond 56°</td><td>bunker en korte hoge ballen</td><td>ja</td></tr>
<tr><td><strong>Putter</strong></td><td>bijna vlak</td><td>rollen op de green</td><td>ja, altijd</td></tr></tbody></table>
<h2>Heb je als beginner een driver nodig?</h2>
<p>Nee. De driver is de langste club met de minste loft en daardoor het moeilijkst recht te slaan. Begin met een fairwaywood of hybride van de tee. Koop je toch een driver, kies dan meer loft: dat helpt de bal de lucht in.</p>
<h2>Hoeveel clubs mag je meenemen?</h2>
<p>Maximaal 14, volgens golfregel 4.1b. Begin je met minder, dan mag je tijdens de ronde aanvullen tot 14.</p>
<h2>In welke volgorde leer je de clubs?</h2>
<ol><li>Putter: ongeveer elke hole eindigt ermee.</li><li>Sandwedge of pitching wedge voor korte slagen rond de green.</li><li>IJzer 7 voor je volle swing.</li><li>Hybride of fairwaywood voor lengte.</li><li>Driver, als de rest betrouwbaar gaat.</li></ol>''',
faq=[('Wat is de makkelijkste golfclub voor beginners?','Meestal ijzer 7. De lengte is overzichtelijk en er is genoeg loft om de bal in de lucht te krijgen. Daarom beginnen veel lessen ermee.'),
('Wat betekent loft?','Loft is de hoek van het clubblad. Meer loft betekent een hogere en kortere bal, minder loft een lagere en langere.'),
('Is een hybride beter dan een lang ijzer?','Voor de meeste beginners wel. Een hybride combineert eigenschappen van een houten club en een ijzer en werkt ook uit hoger gras.')],
src=['deca','randa','golfnl'])

page(slug='ballen-schoenen-tas',nav='Ballen, schoenen, tas',title='Golfballen, schoenen en tas: wat heb je echt nodig?',
desc='Welke golfballen, schoenen en tas je als beginner nodig hebt, wat het kost en wat je beter kunt overslaan.',
answer='Koop tweedelige golfballen van € 1 tot € 2 per stuk, want je verliest er in het begin veel. Een draagtas met standaard is het handigst bij een halve set. Golfschoenen zijn prettig op nat gras, maar voor je eerste lessen zijn sportschoenen met profiel vaak genoeg. Een afstandsmeter, trolley en dure ballen kunnen wachten.',
body='''<h2>Welke golfballen zijn goed voor beginners?</h2>
<p>Kies ballen met twee lagen (2-piece). Ze gaan makkelijk ver, geven weinig ongewild effect en zijn stevig. Decathlon raadt spelers tot ongeveer handicap 15 aan niet meer dan € 1 tot € 2 per bal uit te geven. Ballen met drie of meer lagen en een urethaan buitenlaag geven meer spin rond de green, maar daar heb je pas iets aan als je de bal regelmatig goed raakt.</p>
<h2>Welke golftas past bij een halve set?</h2>
<table><caption>Tassoorten</caption><thead><tr><th>Tas</th><th>Voordeel</th><th>Past bij</th></tr></thead><tbody><tr><td>Draagtas met standaard</td><td>licht, staat zelf</td><td>lopen met 6 tot 10 clubs</td></tr><tr><td>Cartbag</td><td>veel vakken, stevig</td><td>trolley of buggy, hele set</td></tr></tbody></table>
<h2>Heb je golfschoenen nodig?</h2>
<p>Niet voor je eerste les. Ga je de baan op, dan geven golfschoenen meer grip, vooral op nat gras en hellingen. Reken op ongeveer € 60 tot € 120 en kies liever een waterdicht paar. Vraag je club wat er is toegestaan.</p>
<h2>Wat neem je mee naar je eerste ronde?</h2>
<ul class="check"><li>Zes tot twaalf ballen</li><li>Een handvol tees</li><li>Een pitchvork om de green te herstellen</li><li>Een balmarker of muntje</li><li>Een handschoen voor je bovenste hand</li><li>Regenjas en water</li><li>Je golfpas</li></ul>
<h2>Wat kun je voorlopig overslaan?</h2>
<p>Een afstandsmeter, een elektrische trolley, een extra wedge en premium ballen. Dat geld levert je als beginner meer op in lessen.</p>''',
faq=[('Hoeveel golfballen heb je nodig voor een ronde?','Neem er als beginner zes tot twaalf mee voor negen holes. Met waterhindernissen of veel rough liever twaalf.'),
('Zijn gebruikte golfballen (lakeballs) goed?','Voor oefenrondes prima, zolang de buitenkant niet gescheurd of ruw is. Ze zijn meestal goedkoper dan nieuwe ballen.'),
('Aan welke hand draag je een golfhandschoen?','Aan de hand die bovenaan de grip zit. Voor rechtshandige spelers is dat links.')],
src=['decabal','belv'])

page(slug='kosten-golf-beginnen',nav='Kosten',title='Wat kost het om te beginnen met golf?',
desc='Een startuitrusting kost ongeveer € 340 tot € 385, zonder lessen. Bekijk de rekensom per onderdeel en waar je op kunt besparen.',
answer='Een complete startuitrusting voor golf kost ongeveer € 340 tot € 385, zonder lessen. Dat is een halve set, een tas, instapschoenen en twaalf ballen. Lessen en greenfees komen erbij en verschillen per baan. Huur of leen clubs tijdens je eerste lessen, dan geef je niets uit voordat je weet of je golf leuk vindt.',
body='''<h2>Wat kost een startuitrusting?</h2>
@@KOST@@
<p>De goedkoopste set is dus niet per se veel goedkoper. Zodra je de tas meerekent, scheelt het tussen deze twee voorbeelden € 42,01.</p>
<h2>Wat kosten golflessen?</h2>
<p>Dat bepaalt elke club zelf. GOLF.NL deelt Golfstart in op zes lessen om de baan op te mogen en tien lessen voor handicap 54. Aanbieders op dat platform moeten vooraf duidelijk zijn over alle kosten, ook die voor het vervolg. Vraag altijd of clubs, ballen en registratie zijn inbegrepen.</p>
<h2>Waar kun je op besparen?</h2>
<ul><li><strong>Wachten met kopen.</strong> Bij veel lessen kun je clubs lenen. Vraag het na.</li><li><strong>Halve set.</strong> Je mist clubs die je toch nog niet goed raakt.</li><li><strong>Tweedehands tas en trolley.</strong> Die slijten nauwelijks zichtbaar in je spel.</li><li><strong>Goedkope ballen.</strong> Je raakt ze toch kwijt.</li></ul>
<h2>Waarop kun je beter niet besparen?</h2>
<p>Op de juiste lengte van je clubs en op een paar goede lessen. Een verkeerd aangeleerde swing kost later meer tijd en geld dan een duurdere set.</p>''',
faq=[('Is golf een dure sport om mee te beginnen?','De uitrusting is een eenmalige uitgave van ongeveer € 340 tot € 385. Daarna hangen je kosten vooral af van hoe vaak en waar je speelt. Spelen zonder lidmaatschap, per greenfee, kan goedkoper zijn als je weinig speelt.'),
('Kun je golf proberen zonder clubs te kopen?','Ja. Bij veel golfbanen kun je bij een kennismakingsles clubs lenen of huren. Vraag dat bij je aanmelding.')],
src=['golfnl','prijs','decabal','belv','ngf'])

page(slug='handicap-54',nav='Handicap 54',title='Handicap 54, GVB en baanpermissie uitgelegd',
desc='Het GVB heet nu handicap 54. Lees wat een golfbaanpermissie is, in welke stappen je handicap 54 haalt en wanneer je clubs koopt.',
answer='Handicap 54 is het officiële instapniveau in de Nederlandse golf en de opvolger van het golfvaardigheidsbewijs (GVB). Je haalt eerst je NGF-golfbaanpermissie; daarna kan je handicap 54 geregistreerd worden. Het laat zien dat je de basis, de regels en de etiquette kent. Op de meeste banen heb je het nodig om zelfstandig te spelen.',
body='''<h2>Bestaat het GVB nog?</h2><p>Niet onder die naam. Wat vroeger het golfvaardigheidsbewijs was, heet nu handicap 54. Mensen gebruiken de oude term nog veel, maar bedoelen hetzelfde instapniveau.</p>
<h2>In welke stappen haal je handicap 54?</h2>
<ol class="steps"><li><strong>Neem lessen.</strong> Je leert de basistechniek, regels en etiquette. Via Golfstart zoek je een club in de buurt.</li><li><strong>Haal je golfbaanpermissie.</strong> Daarmee mag je de baan op.</li><li><strong>Laat zien dat je kunt spelen.</strong> Je club vertelt je hoe de toets of ronde verloopt.</li><li><strong>Laat je registreren bij de NGF.</strong> Je krijgt een golfpas en kunt je handicap bijhouden.</li></ol>
<p>Pas op voor aanbiedingen als “handicap 54 zonder oefenen”. De NGF verbiedt aanbieders op het Golfstart-platform om dat soort garanties te geven.</p>
<h2>Wanneer koop je je eerste clubs?</h2><p>Na ongeveer drie lessen. Dan weet je of je doorgaat, en je pro kan meekijken naar lengte en flex. Eerder kopen hoeft niet.</p>
<h2>Hoeveel golfers telt Nederland?</h2><p class="big"><strong>445.009</strong> geregistreerde golfers op 1 april 2026, 3,3 procent meer dan een jaar eerder. De meeste wonen in Zuid-Holland (98.409), Noord-Holland (89.885) en Noord-Brabant (80.005).</p>''',
faq=[('Wat is het verschil tussen baanpermissie en handicap 54?','De baanpermissie is de eerste stap, waarmee je de baan op mag. Handicap 54 is het officiële instapniveau dat daarna bij de NGF wordt geregistreerd.'),
('Kun je golfen zonder handicap 54?','Ja, tijdens lessen, op de driving range en op banen die een baanpermissie accepteren. Vraag de baan vooraf wat nodig is.'),
('Hoeveel lessen heb je nodig voor handicap 54?','GOLF.NL gaat bij Golfstart uit van zes lessen om de baan op te gaan en tien lessen voor handicap 54. Hoeveel jij nodig hebt, hangt af van hoeveel je oefent.')],
src=['ngf','anwb','golfnl','green'])

page(slug='over',nav='Werkwijze',title='Zo maken we onze keuzehulp',
desc='Hoe Golfsetwijzer adviezen maakt, welke bronnen we gebruiken en hoe we geld verdienen.',
answer='Golfsetwijzer helpt beginnende golfers in Nederland aan een passende eerste uitrusting. We combineren onafhankelijke tests, officiële regels en winkelprijzen, en noemen bij elke pagina onze bronnen. We verdienen aan sommige winkellinks. Dat verandert de volgorde van de sets niet: die komt van de test van GOLF.NL.',
body='''<h2>Hoe komt een advies tot stand?</h2><ul><li><strong>Type set:</strong> op basis van hoe vaak je speelt.</li><li><strong>Lengte:</strong> met de tabel van GolfLink, omgerekend naar centimeters.</li><li><strong>Flex:</strong> met de snelheidstabel van MyGolfSpy en GOLF.com.</li><li><strong>Welke sets je ziet:</strong> alles binnen je budget, in de volgorde van GOLF.NL. Welke winkel commissie betaalt, telt niet mee.</li></ul>
<h2>Hebben jullie de sets zelf getest?</h2><p>Nee. We zeggen het erbij als een oordeel van iemand anders komt. Zodra we zelf testen, staat dat duidelijk op de pagina, met datum en foto’s.</p>
<h2>Hoe verdient deze site geld?</h2><p>Links met een sterretje (*) zijn bedoeld als affiliatelinks. Koop je via zo’n link iets, dan kunnen we commissie krijgen. Jij betaalt niets extra. Sets zonder commissie staan er net zo goed tussen.</p>
<h2>Hoe actueel zijn de prijzen?</h2><p>Bij elke prijs staat wanneer die is gezien. Prijzen en voorraad veranderen, dus de winkel is altijd leidend.</p>''',faq=[],src=['golfnl','golflink','mgs'])
