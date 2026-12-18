---
title: Prestaties
summary: Wat het spelscript voor elke prestatie in het Vrije spel controleert en wanneer, welke alleen voertuigen, vracht en dieren van het basisspel tellen, en welke controles aan de engine worden overgelaten.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | prestaties die het spelscript zelf ontgrendelt
fact: 500 m | hoogte van de eerste wagon van een trein bij een halte voor Topper
fact: < 1 % | reputatie van de stad voor De hatelijke nul
fact: 10 | bezienswaardigheden die dezelfde dichtstbijzijnde stad moeten hebben voor Overzichtelijk
---

De officiële wiki noemt 41 prestaties. Het spelscript (`achievements.script.tl`) ontgrendelt er zelf **17** en voedt **9 spelbrede tellers**; de rest (campagne, weer, stadsgrootte, magazijn, rente, boosters, auto's, 1900-2000, stoom in de jaren 2000) wordt elders gecontroleerd, door de engine of het platform. Elke controle vraagt eerst aan de engine of de prestatie nog ontgrendeld kan worden; of mods of instellingen dat blokkeren, wordt daar beslist (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Prestaties die het script controleert

| Prestatie | Wat het script controleert | Bron |
|---|---|---|
| **Pakket bezorgd** | één vrachtstuk bereikt zijn bestemming | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **Mede mogelijk gemaakt door** | één subsidie voltooid | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Subsidiepakker** | 10 subsidies voltooid zonder mislukte ertussen; een mislukte subsidie zet de telling terug op 0 | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Zorgplicht** | de leveringsbeoordeling van een stad wordt **Uitstekend** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Stedelijke ontwikkeling** | een stad stijgt een niveau | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Groeiende vraag** | een stad krijgt vraag naar een nieuw vrachttype | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **De hatelijke nul** | de Reputatie van een stad **daalt** tot onder **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Promotie** | het bedrijf stijgt een rang | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **Carrièreladder** | het bedrijf bereikt de hoogste rang | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Landschapsverfraaiing** | je plaatst bomen, en alleen bomen, in één bouwactie (niets verwijderd, niet via herbebossing) | `achievements.script.tl:413-444` |
| **Perfectionist** | hetzelfde station wordt gesloopt, herbouwd, gesloopt en herbouwd, in die volgorde, zonder dat ertussen een ander station wordt gebouwd of verwijderd | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Overzichtelijk** | minstens 10 bezienswaardigheden, je hoofdkwartier inbegrepen, hebben dezelfde dichtstbijzijnde stad | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Topper** | een van je treinen komt aan bij een halte met de eerste wagon hoger dan **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Offshore** | een van je helikopters komt aan bij een halte van een olieplatform | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Opgescheept** | elk scheepsmodel van het basisspel vaart tegelijk op een van je scheepvaartlijnen | `achievements.script.tl:825-866` |
| **Buitenaards bezoek** | je klikt op een ufo | `achievements.script.tl:883-896` |
| **Tijdreiziger** | je verandert het tijdstip van de dag met de hand | `achievements.script.tl:929-934` |

- **Perfectionist** telt alleen een bouwactie die één heel station toevoegt of verwijdert: een perron of module aan een station toevoegen telt niet (`achievements.script.tl:335-336`).
- **Overzichtelijk** telt elke bezienswaardigheid wanneer ze af is, voor de stad die er op dat moment het dichtst bij ligt; een gesloopte bezienswaardigheid gaat uit de telling, en het hoofdkwartier gaat bij een uitbreiding naar zijn nieuwe dichtstbijzijnde stad (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). Er wordt gecontroleerd bij elke wijziging van de telling van een stad, dus ook een stad die er al 10 of meer had, ontgrendelt hem (`achievements.script.tl:806`).
- **Opgescheept** wordt alleen gecontroleerd als een scheepsmodel dat nog nooit gestopt heeft bij een halte aankomt; het kijkt naar de voertuigen van je scheepvaartlijnen, niet naar schepen in een depot (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **De hatelijke nul** vraagt om Reputatie, niet om een andere beoordeling: zie [Reputatie van steden](reputation.html).

```tip scripts
Topper controleert de hoogte van de eerste wagon wanneer de trein stopt, niet de hoogte van het stationsgebouw. Bouw het station op een berg boven 500 m en laat er één trein rijden.
```

## Spelbrede tellers

Deze lopen door van spel tot spel (het platform bewaart ze). Het script stuurt alleen wat sinds de vorige controle is veranderd.

| Teller | Prestatie | Wat telt | Bron |
|---|---|---|---|
| Spoorlengte | **Reis om de aarde** | de groei van de totale lengte in het logboek (in km); er gaat niets af als je sloopt | `achievements.script.tl:593-605` |
| Bevolking | **Wereldbevolking** | de groei van de bevolking van de kaart, vanaf de bevolking bij het laden van het spel | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Reizigers | **Alles voor de reiziger** | reizigers die een reis op een van je lijnen hebben afgemaakt | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Vracht | **Goed, beter, best** | afgeleverde vrachtstukken | `achievements.script.tl:625-631` |
| Klimaten | **Ultieme tycoon** | het klimaat van de kaart, wanneer het bedrijf daar de hoogste rang bereikt | `achievements.script.tl:633-649` |
| Inkomsten | **Zwemmen in het geld** | je opgetelde inkomsten, in miljarden | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Vrachttypes | **Door weer en wind** | elk vrachttype van het basisspel één keer afgeleverd | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Voertuigen | **Kenner** | elk voertuigmodel van het basisspel dat één keer bij een halte aankomt | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Dieren | **Dierenvriend** | elk dier van het basisspel waarop je één keer klikt | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Voertuigen, vracht en dieren uit mods tellen nooit mee voor deze tellers: alleen bestanden van het basisspel (`::/vehicle`, `::/cargos`, `::/animal`) worden genomen (`achievements.script.tl:16-26`).
- Voor Kenner moet een voertuig **bij een halte aankomen** van een lijn; kopen is niet genoeg.

```engine
Of een prestatie nog ontgrendeld kan worden (isAchievementUnlockable), of de tellers uitgeschakeld zijn (areStatsDisabled), de doelen van elke teller en de 24 prestaties die niet in het script staan, worden door de engine en het platform afgehandeld. De officiële wiki zegt dat prestaties over het algemeen niet beschikbaar zijn met niet-cosmetische mods of met spelinstellingen die afwijken van de standaardwaarden.
```

## Mods en prestaties

Mods gebruiken schakelt prestaties **niet** vanzelf uit. Twee dingen bepalen het: of elke actieve mod als **cosmetisch** is gemarkeerd, en of de spelinstellingen op de standaardwaarden blijven.

- Elke mod heeft een `cosmetic`-vlag in zijn `mod.json`. De eigen API-documentatie van het spel (map `api/tealdef`, veld `ModDesc.cosmetic`) zegt: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing" (als de mod puur cosmetisch is, kunnen er nog steeds prestaties worden behaald).
- De officiële DLC's en campagnemissies zijn ook mods, en ze zijn allemaal als cosmetisch gemarkeerd (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- Op de pagina voor een nieuw spel en de pagina voor het laden van een spel vraagt het spel of de lijst met actieve mods nog prestaties toestaat (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). Zo niet, dan staat er naast de moeilijkheid een geel label met **"Achievements cannot be earned (…)."** (prestaties kunnen niet worden behaald), met de reden tussen haakjes: **added mods** (mods toegevoegd), **created with mods** (gemaakt met mods, de vlag hieronder) of **foreign savegame** (savegame van een andere gebruiker) (`savegame_react_util.tl:923-969`).
- Elke savegame heeft ook een eigen vlag (`achievementsEarnable`). Staat die uit, dan toont de laadpagina ook dit gele label, welke mods je nu ook kiest (`savegame_react_util.tl:934-935`). Alleen een mod die prestaties weer geforceerd aanzet, wordt opnieuw gecontroleerd (`savegame_react_util.tl:938-939`).
- De spelinstellingen (moeilijkheid en de andere spelparameters) zijn een tweede reden: met waarden die afwijken van de standaardwaarden staat de moeilijkheid op **Custom** (aangepast) (`difficulty_util.tl:201-229`) en zijn prestaties volgens de officiële wiki niet beschikbaar.

Een spel met alleen cosmetische mods en standaardinstellingen kan dus nog steeds prestaties opleveren. Eén niet-cosmetische mod, of instellingen die afwijken van de standaardwaarden, is genoeg om ze te blokkeren, en een savegame die eenmaal geblokkeerd was, blijft geblokkeerd.

```engine
Welke instellingen precies als "afwijkend van de standaardwaarden" tellen, en wanneer de vlag van de savegame wordt gezet, wordt door de engine bepaald: niet in de leesbare bestanden.
```

```tip scripts
De regel van het spel zelf is duidelijk: prestaties betekenen alleen iets als iedereen volgens dezelfde regels speelt; wat heeft het anders voor zin? Een prestatie behaald door de regels te buigen is eigenlijk geen prestatie. De scripts blokkeren ze zodra er een niet-cosmetische mod actief is, en een savegame blijft geblokkeerd als hij dat ooit was. Je hoeft niet elke mod te controleren: staat het gele label naast de moeilijkheid er, dan staan prestaties uit; zo niet, dan tellen ze. Een goede manier van spelen: haal de prestaties met de standaardinstellingen en alleen cosmetische mods, en gebruik aparte vrije of sandbox-spellen voor gameplay-mods en aangepaste instellingen.
```

## Goed om te weten

- Elke "eerste keer"-prestatie wordt vergeleken met de vorige controle: ze vraagt om een **nieuwe** gebeurtenis in een spel waarin de prestatie nog open is; een oude subsidie of rang uit een opgeslagen spel telt niet opnieuw (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Je rang, subsidies en Reputatie worden uitgelegd in [Bedrijfsrang, voordelen en hoofdkwartier](company.html), [Subsidies](subsidies.html) en [Reputatie van steden](reputation.html).

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 17 prestaties en 9 tellers staan in het script. Het verfijnt de officiële teksten: Zorgplicht betekent dat de leveringsbeoordeling Uitstekend bereikt, De hatelijke nul een Reputatie onder 1 %, Topper de eerste wagon boven 500 m, Perfectionist slopen-herbouwen-slopen-herbouwen van hetzelfde station, en Opgescheept alle scheepsmodellen van het basisspel tegelijk op lijnen. Alleen voertuigen, vracht en dieren van het basisspel tellen voor de tellers.
result: refines
```
