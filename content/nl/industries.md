---
title: Industrie
summary: Productieregels, voorraden, percelen en uitbreiding, waarom een industriebedrijf niet groeit of geen boost heeft, wanneer een ongebruikt bedrijf sluit, en hoe nieuwe bedrijven verschijnen.
domain: industries
official: gamemanual:simulation:industriescargos
status: verified
updated: 2026-12-17
game: 40464
fact: 5 jaar | zonder laden of verbruik maken een bedrijf kandidaat voor sluiting
fact: 1,1 % | kans per jaar bij Zelden (standaard), daarna 730 dagen aftellen
fact: +50–150 % | bonus van boostervracht, vast per bedrijf
fact: 3 maanden | bonus per partij boostervracht
fact: ×2/3 – ×1,5 | Doeldichtheid industriebedrijven: nieuwe bedrijven kun je niet uitzetten
---

Elk industriebedrijf werkt met **regels**: „neem dit uit de invoervoorraad, leg dat in de uitvoervoorraad”, een vast aantal keer per jaar. Grondstofbedrijven (mijnen, boerderijen, bronnen) hebben geen invoer nodig; hun grootte komt van hun **percelen**. Twee boosts kunnen de productie vermenigvuldigen: **boostervracht** (alleen grondstofbedrijven) en **arbeiders**.

## Productieregels

- Een regel geeft de gebruikte en gemaakte vracht per ronde, en hoeveel rondes per jaar: een ronde duurt een jaar ÷ dat getal, korter door de boosts bij productieregels (`industry_react_util.tl:51-57`). Het onderdeel Productie van het bedrijfsvenster toont dit met kleine getallen.
- Het getal **Max.** in het venster is: per ronde × rondes per jaar × de groottefactor (`rule.consumptionFactor`) × de boosts × de instelling **Productiviteit industrie**, de laatste twee alleen bij productieregels (`industry_util.tl:310-379`, `industry_util.tl:357-362`).
- **Productiviteit industrie**: 50 %, 75 %, 100 %, 150 % of 200 %. Voorinstellingen: Makkelijk 150 %, Gemiddeld 100 %, Moeilijk 75 %, Heel moeilijk 50 % (`difficulty_util.tl:41`, `difficulty_util.tl:93`, `difficulty_util.tl:120`, `difficulty_util.tl:148`, `difficulty_util.tl:175`, `mod.script.tl:211-212`).
- Voorbeeld, Staalbedrijf: 6 ijzererts + 6 steenkool → 3 staal + 4 plaatmetaal, 121,7 rondes per jaar: 730 ijzererts en 730 steenkool → 365 staal en 487 plaatmetaal (`steel_mill.con.lua:46-74`). Ontbreekt één invoer, dan staat de regel stil.
- De Conservenfabriek heeft twee regels: vis + plaatmetaal, of vlees + plaatmetaal (`food_factory.con.lua:46-77`).

```engine
De engine voert de regels uit. Hij kan een ronde langer maken: de tooltip toont dan „(+ … vanwege bezorgtijd)” (`industry_react_util.tl:61-76`). Wanneer en hoeveel staat niet in de scripts, dus de echte productie kan onder Max. blijven.
```

## Voorraden

- Elke vracht heeft een eigen voorraad met een grens: bijv. een Steenkolenmijn houdt 100 gereedschap en 400 steenkool, een Staalbedrijf 800 ijzererts, 800 steenkool, 400 staal en 500 plaatmetaal (`coal_mine.con.lua:47-70`, `steel_mill.con.lua:46-74`).
- Voorraden bederven nooit (`industryutil.lua:40-44`): vracht wacht zo lang als nodig.
- Een volle uitvoervoorraad stopt de productie niet: het overschot wordt weggegooid (officiële wiki). De grafiek **Vrachtstroom** toont **Verbruikt**, **Gemaakt** en **Vernietigd** (`industry_eow.script.tl:807-819`).
- Met de bouwparameter **Invoer** op Uit verliezen de regels hun invoer en heeft het bedrijf geen invoervoorraad (`industryutil.lua:321-329`, `industryutil.lua:425-429`, `industryutil.lua:474-484`).

## Percelen en uitbreiding

- Grondstofbedrijven en het Veeteeltbedrijf hebben **percelen** (velden, mijnschachten, boortorens). Hun niveau is hun aantal percelen (`industryutil.lua:647-662`).
- De regel groeit met de percelen: productie per ronde × percelen ÷ **alle percelen van dat bedrijfstype**, afgerond, minstens 1. De invoer daalt met hetzelfde deel, naar boven afgerond, minstens 1, maar helemaal niet als één productie haar volle hoeveelheid houdt (bijvoorbeeld een productie van 1, die niet lager kan); boosterregels worden nooit verlaagd (`industryutil.lua:267-301`). Een Steenkolenmijn (8 perceeltypes) met 4 percelen maakt 8 steenkool per ronde in plaats van 16.
- Elk bedrijf krijgt een maximum: willekeurig tussen de helft van de percelen en allemaal, of Klein / Middel / Groot (50 / 75 / 100 %) met de parameter **Grootte industriebedrijf** (`industryutil.lua:564-582`). Een mijn met maximum 5 van 8 haalt nooit de volle regel.
- Bij Middel: als 75 % afgerond alle percelen geeft, is het maximum alle percelen min één (`industryutil.lua:568-571`). Een nieuw bedrijf begint met de percelen die de engine bij het plaatsen bouwt; zijn niveau komt daarvan (`industryutil.lua:647-662`).
- Elk half jaar **speltijd** kan het spel **één perceel** toevoegen (`industries_config.res.lua:5`, `industries.script.tl:308-314`). Er wordt een half standaardjaar gebruikt, dus de kalendersnelheid verandert niet hoe vaak (zie [Speltijd en kalender](time.html)).
- De kans is (score − 25 %) ÷ 50 %, met score = productiescore × het deel van de productie dat je vervoert (hoogstens 1): 25 % of minder nooit, 75 % of meer altijd (`industries.script.tl:315-326`).
- Een bedrijf waarvan je de vracht niet vervoert, **groeit dus nooit**. Fabrieken hebben geen percelen en groeien nooit.
- Op het maximum zegt het venster **Industriebedrijf is uitgebreid naar zijn maximale potentieel.**; staan gebouwen, sporen of wegen in de weg, dan **Industriebedrijf kan niet verder worden uitgebreid.** (`industry_react_util.tl:588-602`, `industries.script.tl:69-94`). Geen script haalt percelen weg; volgens de officiële wiki verlagen gesloopte percelen de productie.
- Het spelscript slaat bedrijven over die van jou zijn, bedrijven met handmatige ontwikkeling en bedrijven die aftellen naar sluiting: die krijgen er nooit een perceel van (`industries.script.tl:252-257`, `industries.script.tl:291-307`).
- Elke industrie krijgt vanaf 1940 een nieuw uiterlijk (het olieplatform vanaf 1950). Is dat jaar bereikt, dan bouwt een geslaagde groeiworp haar opnieuw in het nieuwe uiterlijk in plaats van een perceel toe te voegen (`industries.script.tl:16-34`, `industries.script.tl:328-338`). Vóór dat jaar houdt ze de oude wegen, en het olieplatform heeft geen helikopterhalte (`industryutil.lua:49-62`, `industryutil.lua:163-166`).

Voorbeeld, **Houthakkerskamp**: 20 percelen, 8 boomstammen per ronde, 30,4 rondes per jaar (`forest.con.lua:57-69`, `forest.con.lua:78-101`). Per ronde maakt het 8 × percelen ÷ 20, afgerond, minstens 1 (`industryutil.lua:273-283`):

| Percelen (niveau) | Boomstammen per ronde | Boomstammen per jaar (Max., zonder boost, Productiviteit 100 %) |
|---|---|---|
| 1–3 | 1 | 30 |
| 4–6 | 2 | 61 |
| 7–8 | 3 | 91 |
| 9–11 | 4 | 122 |
| 12–13 | 5 | 152 |
| 14–16 | 6 | 183 |
| 17–18 | 7 | 213 |
| 19–20 | 8 | 243 |

De productie groeit in stappen: een nieuw perceel verhoogt de productie niet altijd.

## Waarom groeit mijn industrie niet?

```diagram ind_growth
```

1. **Vracht niet vervoerd**: de score telt het deel van de productie dat in jouw voertuigen geladen wordt. Bij een productiescore van 100 % geeft 25 % of minder vervoeren geen kans, 50 % een kans van de helft, 75 % of meer een perceel elk half jaar.
2. **Op het maximum**: **Industriebedrijf is uitgebreid naar zijn maximale potentieel.** Het maximum wordt bij de bouw geloot (de helft tot alle percelen) en verandert nooit.
3. **Geblokkeerd**: **Industriebedrijf kan niet verder worden uitgebreid.** Haal de wegen, sporen of gebouwen weg op de plek van het volgende perceel (getoond in het venster).
4. **Geen grondstofbedrijf**: fabrieken hebben geen percelen.
5. **Aftellen naar sluiting**, van jou of handmatige ontwikkeling: geen groei door het script (hierboven).
6. **Geen productie**: een bedrijf dat in het jaar niets produceert, wordt overgeslagen (`industries.script.tl:315-318`).

```tip scripts
**Laat een mijn of boerderij groeien door minstens 75 % van de productie te vervoeren en de productiebeoordeling hoog te houden.** De kans gebruikt productiebeoordeling × vervoerd deel: bij 25 % of minder geen nieuw perceel; bij 75 % of meer met 100 % productiebeoordeling elk half jaar één, tot het maximum.
```

```engine
De productiescore (getProductionRating), de jaarproductie en de vervoerde hoeveelheid (getCargoOutputPerYear, getCargoShippedPerYear), en waar een nieuw perceel komt (makeIndustryExtendProposal) zijn waarden van de engine.
```

## Boostervracht

De 13 grondstofbedrijven hebben een tweede regel, de **booster**: hij neemt 4 keer per jaar een partij boostervracht uit de invoervoorraad en geeft een bonus zolang hij loopt.

| Bedrijf | Percelen | Op volle grootte, per jaar | Boosterpartij (4 per jaar) | Bron |
|---|---|---|---|---|
| Kleigroeve | 8 | 365 klei | 12 gereedschap | `clay_pit.con.lua:45-85` |
| Steenkolenmijn | 8 | 320 steenkool | 13 gereedschap | `coal_mine.con.lua:47-88` |
| Katoenplantage | 21 | 274 wol | 17 kunstmest | `cotton_farm.con.lua:45-101` |
| Landbouwbedrijf | 20 | 274 graan + 183 groente | 17 kunstmest | `farm.con.lua:47-109` |
| Visgrond | 18 | 263 vis | 12 gereedschap | `fishing_grounds.con.lua:47-104` |
| Houthakkerskamp | 20 | 243 boomstammen | 15 machines | `forest.con.lua:47-102` |
| IJzerertsmijn | 8 | 365 ijzererts | 15 machines | `iron_ore_mine.con.lua:47-87` |
| Olieplatform | 9 | 365 ruwe olie | 12 machines | `oil_platform.con.lua:49-100` |
| Oliebron | 14 | 548 ruwe olie | 15 machines | `oil_well.con.lua:47-97` |
| Steengroeve | 7 | 365 stenen | 12 gereedschap | `quarry.con.lua:47-86` |
| Rubberplantage | 23 | 365 rubber | 17 kunstmest | `rubber_farm.con.lua:44-105` |
| Baggeraar | 9 | 365 zand | 15 machines | `sand_excavator.con.lua:47-95` |
| Zandgroeve | 8 | 365 zand | 12 gereedschap | `sand_pit.con.lua:47-87` |

- De bonus wordt één keer per bedrijf geloot: **+50 % tot +150 %**, afgerond op 1 % (`industryutil.lua:436-447`). Het onderdeel Booster toont hem als „+X %” (`industry_util.tl:428-434`). Met de parameter **Boostfactor** is hij in plaats daarvan +50 %, +75 %, +100 %, +125 % of +150 % (`industryutil.lua:331-341`).
- Het venster toont de booster actief zolang zijn laatste partij duurt (3 maanden), of zodra de voorraad een volle partij bevat (`industry_util.tl:55-91`).
- De partij krimpt **niet** met de percelen: een kleine mijn vraagt evenveel gereedschap als een grote (`industryutil.lua:269-271`).
- Beide boosts vermenigvuldigen: productie × arbeidersfactor × (1 + boosterbonus) (`industry_util.tl:42-104`).

## De werknemersboost

De helft van de arbeidsplaatsen (bijvoorbeeld 10 van 20) moet bezet zijn door inwoners die in de laatste 2 jaar **met jouw passagierslijnen zijn aangekomen** (`industry_productivity_util.tl:3`, `industry_productivity_util.tl:35-48`, `industry_productivity_util.tl:74`). De factor is willekeurig tussen ×1,5 en ×2,5, vast per bedrijf; een gebouw kan een eigen factor instellen (`industry_productivity_util.tl:58-72`). Alleen toegewezen werknemers tellen niet. Details: [Werknemers en de werknemersboost](workers.html).

## Waarom heeft mijn industrie geen boost?

1. **Geen grondstofbedrijf**: fabrieken hebben geen boosterregel, alleen de werknemersboost (`steel_mill.con.lua:64-73`).
2. **Partij onvolledig**: de voorraad moet een volle partij bevatten, bijv. 13 gereedschap voor een Steenkolenmijn. Onder 4 partijen per jaar (52 gereedschap) stopt de boost tussen leveringen.
3. **Verkeerde vracht**: gereedschap, machines of kunstmest naargelang het bedrijf (tabel hierboven).
4. **Werknemers**: toegewezen is niet genoeg; het onderdeel Booster telt aankomsten („12/10”) (`industry_react_util.tl:617-654`). Zie [Werknemers en de werknemersboost](workers.html).

```tip scripts
**Voor een booster die nooit stopt: lever minstens 4 volle partijen per jaar** (52 gereedschappen voor een kolenmijn). Elke partij houdt de bonus 3 maanden.
```

## Wanneer sluit een ongebruikt industriebedrijf?

```diagram ind_closure
```

De controle loopt elke 100 updates voor elk bedrijf (`industries.script.tl:242-243`):

1. **Kandidaat**: geen vracht in een voertuig **geladen** en niets **verbruikt** gedurende **5 jaar** (vanaf de bouw als nooit) (`industry_spawn_util.tl:8-34`, `industries_config.res.lua:6`). Alleen produceren telt niet.
2. **Toeval**: een kandidaat wordt bij elke controle getrokken met een deel van de jaarlijkse kans van de instelling **Frequentie van industriesluitingen** (tabel hieronder), zodat het over een jaar die kans oplevert (`industries.script.tl:242-243`, `industries.script.tl:264-275`).
3. **Aftellen**: de melding **Sluiting van industrie** verschijnt, met 2 jaar (730 dagen) te gaan (`industries_config.res.lua:7`, `industry_close.script.tl:53-68`). Daarna wordt het bedrijf verwijderd met zijn eigen wegstukken (`industries.script.tl:291-299`, `industries.script.tl:373-382`, `industry_util.tl:560-601`).
4. **Gered**: één keer laden of verbruik tijdens het aftellen breekt het af (`industries.script.tl:278-281`). Een aangenomen subsidie **Bevoorraad industriebedrijf** of **Werknemers vervoeren** ervoor breekt het aftellen af zolang de subsidie loopt (`subvention_util.tl:473-484`, `subvention_util.tl:478-483`). De 5-jaartest wordt niet gereset (`industry_spawn_util.tl:21-25`): als er niets wordt geladen of verbruikt, kan het bedrijf later opnieuw gemarkeerd worden.

```tip scripts
**Melding Sluiting van industrie? Eén keer laden of één levering in de 730 dagen breekt het af.** Een aangenomen subsidie Bevoorraad industriebedrijf of Werknemers vervoeren voor dat bedrijf breekt het af zolang de subsidie loopt, maar blijf iets laden: de 5-jaartest wordt niet gereset.
```

| Frequentie van industriesluitingen | Kans per jaar als kandidaat | Helft van de kandidaten gemarkeerd na | Voorinstelling | Bron |
|---|---|---|---|---|
| Nooit | 0 | nooit | Makkelijk | `difficulty_util.tl:94` |
| Zelden (standaard) | 1,1 % | ongeveer 63 jaar | Gemiddeld | `difficulty_util.tl:121` |
| Soms | 2,2 % | ongeveer 32 jaar | Moeilijk | `difficulty_util.tl:149` |
| Vaak | 4,4 % | ongeveer 16 jaar | – | `difficulty_util.tl:37` |
| Zeer vaak | 8,8 % | ongeveer 8 jaar | Heel moeilijk | `difficulty_util.tl:176` |

De kans is 0,011 per jaar × 0, 1, 2, 4 of 8 (`mod.script.tl:184`, `mod.script.tl:217-218`, `difficulty_util.tl:37`). Bedrijven die van jou zijn sluiten nooit, net als bedrijven met handmatige ontwikkeling; zolang sluitingen gepauzeerd zijn (in het basisspel alleen tijdens de tutorial) begint er geen en wordt een lopend aftellen geannuleerd (`industries.script.tl:252-260`, `mission_sim.script.tl:825`, `mission_sim.script.tl:861`).

```engine
Wat telt als „geladen” en „verbruikt” (de logs itemsLoaded en itemsConsumed, bijv. of boostervracht telt), de vlag manualDevelopment, en waarom bedrijven met een depot overgeslagen worden (`industries.script.tl:284-290`) liggen bij de engine. Net als wat de engine doet met een boosterregel zonder invoer (Invoer uit).
```

## Nieuwe industriebedrijven

Het spelscript vraagt nieuwe industrieën aan en de engine plaatst ze. De melding is **New Industry Founded**: "A visionary entrepreneur smells an opportunity for profit and has founded {industry}." (`industry_spawn.script.tl:19-21`); het type heet **Industry Founded** (`industry_spawn.res.lua:6`).

- **Elk half standaardjaar** vraagt het script één nieuwe industrie aan, tenzij nieuwe industrieën uit staan (kaarteditor) (`industries_config.res.lua:8`, `industries.script.tl:129-137`, `industries.script.tl:347-351`).
- **Welk type**: de engine geeft per type een doelaantal. Het script schuift dat half op naar het aantal van dat type dat je echt gebruikt (in de laatste 5 jaar geladen of verbruikt, geteld naar grootte) en houdt de types eronder, de meest ontbrekende eerst (`industries_config.res.lua:10`, `industry_spawn_util.tl:82-90`, `industry_spawn_util.tl:124-164`). Types die steden of bezienswaardigheden nodig hebben gaan voor, en een nodig type dat op de kaart ontbreekt vóór alle andere (`industry_spawn_util.tl:229-272`).
- **Nieuwe vraag**: elke 3 standaarddagen vergelijkt het script wat steden en bezienswaardigheden nodig hebben. Elke wijziging zet 5 extra aanvragen in de rij, één per 3 dagen, die alleen nodige, op de kaart ontbrekende types stichten (`industries_config.res.lua:9`, `industries.script.tl:143-191`).
- **Na een sluiting** kan hetzelfde type een half jaar tot een jaar niet gesticht worden (`industry_spawn_util.tl:3-4`, `industry_spawn_util.tl:92-111`, `industries.script.tl:300-304`).
- Ontbreekt geen enkel type, dan wordt niets gesticht; de plek kiest de engine (`industry_spawn_util.tl:283-285`, `industries.script.tl:124`).

Wat de scripts de engine geven (`mod.script.tl:140-145`, `mod.script.tl:179-181`, `mod.script.tl:209-210`):

| Configuratiewaarde | Waarde | Betekenis |
|---|---|---|
| spawnTargetTimeSpan | 50 × 365,25 standaarddagen | „doeltijd” genoemd: 50 standaardjaren speltijd |
| spawnProbabilityExponent | 3,0 | exponent van de verschijningskans (formule in de engine) |
| spawnIndustries | uit in de kaarteditor, aan in een spel | geen nieuwe bedrijven in de kaarteditor |
| industryDensity | 1 × **Doeldichtheid industriebedrijven** | het doelaantal bedrijven |
| maxNumberPerArea, absoluteMinimum | 0,8 per km² (0,64 op consoles), 24 | een grens per oppervlakte en een minimum (het gebruik ervan zit in de engine) |

**Doeldichtheid industriebedrijven** („Bepaal de doeldichtheid voor het aantal industriebedrijven op de kaart.”): 5 stappen, ×2/3, ×5/6, ×1, ×1,2, ×1,5 (`difficulty_util.tl:55`, `difficulty_util.tl:85`).

- Hij staat in de geavanceerde instellingen, deel economie (`advanced_settings.tl:287-291`), en hoort niet bij de voorinstellingen Makkelijk … Heel moeilijk (`difficulty_util.tl:90-199`).
- In het menu voor een nieuw spel zet **Dichtheid industriebedrijven** (de bedrijven bij de start, dezelfde 5 factoren) **Doeldichtheid industriebedrijven** op dezelfde stap (`new_game_or_map_settings_page.tl:159-166`, `new_game_react_util.tl:288-296`). Wil je ze verschillend, verander het doel daarna in de geavanceerde instellingen.
- **Geen instelling zet het uit**: de laagste stap is ×2/3. Alleen de kaarteditor heeft geen nieuwe bedrijven. Mods kunnen het wel.
- Snelheid: de doeltijd is in standaarddagen, zoals alle speltijdregels, dus de kalendersnelheid en een gepauzeerde kalender zouden het niet moeten vertragen. Gemeten met gepauzeerde kalender: in 1809 s speltijd verschenen 3 nieuwe bedrijven, 760 s en 728 s na elkaar, dus een gepauzeerde kalender houdt ze niet tegen. Gemeten met het [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) in 3 spellen (ongeveer 500 nieuwe bedrijven): nieuwe bedrijven kwamen bij elke kalendersnelheid (×4, ×1, ×0,5, ×0,25) ongeveer **730 s** speltijd na elkaar. Dat is ongeveer 45 kalenderdagen bij ×0,25 en 2 jaar bij ×4. Deze metingen zijn van 40444, voordat het script het overnam; 730 s ligt dicht bij een half standaardjaar (720 s bij 4 s per dag), de nieuwe tussentijd (afgeleid).
- Prospectie voor grondstoffen (hieronder) gebruikt dezelfde engine-aanroep met een stad, dus de engine kent een verschijning „bij een stad” (`company.script.tl:203`). De tutorial gebruikt die ook (`tutorial_init.tl:23-24`).

```engine
Hoe de engine het doelaantal per type bepaalt (Industry Target Density, kaartoppervlak, steden), waar een nieuwe industrie komt en of de 50 jaar doeltijd en de exponent 3 nog gebruikt worden, ligt bij de engine. Geen script verklaart waarom meerdere industrieën van één type dicht bij elkaar kunnen verschijnen ("negen steenkolenmijnen naast elkaar").
```

### Prospectie voor grondstoffen

Het bedrijfsvoordeel **Prospectie voor grondstoffen** zoekt een nieuw bedrijf voor die grondstof bij een stad die jij kiest: één poging per maand, met een kans die stijgt van 20 % tot 60 %, 6 maanden lang (`company_util.tl:14-17`, `company.script.tl:300-308`, `company.script.tl:131-143`). Heeft de grondstof meerdere bedrijfstypes, dan worden die in willekeurige volgorde geprobeerd (`company.script.tl:186-207`). Mislukken alle pogingen, dan komt de vergunning terug (`company.script.tl:107-111`).

## Goed om te weten

- Vervoer vanuit elk grondstofbedrijf dat je wilt laten groeien: niet vervoerde productie blokkeert de uitbreiding, wat de boosts ook zijn.
- Breng boostervracht naar de grootste mijnen en boerderijen: de partij kost hetzelfde, de bonus groeit met de percelen.
- Voorraden bederven niet: je kunt boostervracht vooruit leveren, tot de voorraadgrens (100).
- Boosts verhogen geluid en vervuiling: een Steenkolenmijn gaat van 10 vervuiling naar 15 met één boost en 20 met twee (`coal_mine.con.lua:99-117`).
- Minder nieuwe bedrijven: zet **Doeldichtheid industriebedrijven** op de laagste stap in de geavanceerde instellingen; op nul zetten kan niet.
- Bij de standaardinstelling sluit een ongebruikt bedrijf zelden; bij Zeer vaak laad je af en toe iets.

```check
official: "No goods have been consumed/produced in the last 10 years. No goods have been shipped from this industry in the last 10 years. [...] For abandoned industries there is a countdown of 730 days before the industry is effectively closed." ([Industries and Cargo](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:industriescargos))
scripts: 5 jaar, niet 10, en productie telt niet: alleen vracht die in een voertuig geladen of verbruikt is. Na de 5 jaar is het bedrijf alleen kandidaat: elk jaar wordt het gemarkeerd met een kans van 1,1 % (Zelden) tot 8,8 % (Zeer vaak). Het aftellen duurt 730 dagen, zoals gezegd. Boostervracht geeft +50 % tot +150 % per bedrijf, in partijen die 3 maanden duren. Nieuwe bedrijven: geen aan/uit-instelling, alleen Doeldichtheid industriebedrijven ×2/3 tot ×1,5; geen in de kaarteditor.
result: differs
```
