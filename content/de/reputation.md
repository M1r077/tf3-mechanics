---
title: Ruf der Städte
summary: Was die Wertung Ruf einer Stadt senkt, wie schnell sie zurückkommt, was Feierlichkeiten und Marketingkampagnen wirklich tun und warum eine unterbrochene Straße zwischen zwei Städten so teuer ist.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-17
game: 40464
fact: −33 % | pro unterbrochener Hauptverbindung zu einer anderen Stadt
fact: ≈ 67 % | Erholung pro Jahr bei Kalendertempo ×1 (≈ 200 % während einer Marketingkampagne); das Stadtfenster zeigt 33 % und 100 %
fact: 0,25 % | pro entferntem ausgewachsenem Baum bei der Stadt
fact: 20 Mio. m³ | Geländearbeiten kosten den ganzen Ruf
---

Der **Ruf** ist eine der sechs Wertungen im Stadtfenster, und die Stadtverwaltung nimmt die **niedrigste** davon (siehe [Stadtwachstum](towns.html)). Er beginnt bei 100 % und sinkt nur durch das, was **du** baust oder verfehlst: Geländearbeiten, entfernte Bäume und Felsen, abgerissene Stadtgebäude, gescheiterte Subventionen und unterbrochene Hauptverbindungen. Zeit, Feierlichkeiten und Marketingkampagnen bringen ihn zurück.

```diagram rep_recovery
```

## Was ihn senkt

Jeder Bau, den du bestätigst, wird vor dem Ausführen geprüft; die Kosten gehen an die betroffene Stadt (`towns.script.tl:347-376`, `town_util.tl:980-998`). Nur deine eigenen Bauten zählen, und im Karteneditor zählt nichts (`town_util.tl:996-998`, `towns.script.tl:298`, `towns.script.tl:347`).

| Grund im Stadtfenster | Was Ruf kostet | Quelle |
|---|---|---|
| **Entfernte Bäume** | 0,25 % pro Baum, × Entfernungsfaktor zur nächsten Stadt, × Baumgröße (kleine Bäume zählen weniger) | `town_util.tl:1062-1068`, `town_authority_config.res.lua:5`, `model_metadata_util.lua:655-680` |
| **Entfernte Felsen** | 0,25 % pro Fels, × Entfernungsfaktor | `town_util.tl:1066-1067`, `town_util.tl:802-803` |
| **Landschaftsbau** | 0,000005 % pro m³ angehobenes **oder** abgesenktes Gelände: 20 Millionen m³ = 100 %. Gelände, das Gleise, Straßen und Gebäude formen, zählt auch (ab 10.000 m² verringert, auf die Hälfte ab 50.000 m²) mit 0,000025 % pro m³ (4 Millionen m³ = 100 %), ebenso netto neues Tunnelvolumen | `town_authority_config.res.lua:7-10`, `town_util.tl:1163-1187`, `town_util.tl:1321-1354` |
| **Abgerissene Gebäude** | 100 % für 40,5 % entfernte Kapazität eines Viertels (Wohnungen, Geschäfte oder Arbeitsplätze dieser Stadt) | `town_authority_config.res.lua:6`, `town_util.tl:1083-1102` |
| **Gescheiterte Subvention** | Stadt versorgen: eine zufällig gezogene Strafe, der Rufverlust (10 % bis 60–90 % je nach Risiko) oder eine Geldstrafe; immer der Rufverlust, wenn keine Geldstrafe angeboten wird. Städte verbinden: 10–100 % × Entfernungsfaktor, in **beiden** Städten (siehe [Subventionen](subsidies.html)) | `deliver_cargo_town.script.tl:208-216`, `deliver_cargo_town.script.tl:215-217`, `deliver_cargo_town.script.tl:231`, `deliver_passengers.script.tl:120-121`, `towns.script.tl:426-427` |
| **Unterbrochene Hauptverbindungen** | **1/3** pro andere Stadt, deren Hauptverbindung unterbrochen oder zu lang ist | `town_util.tl:310-328`, `town_util.tl:1526` |

- Jeder Grund ist auf 100 % begrenzt (`town_util.tl:1529-1538`).
- Beim Bauen zeigt der Tooltip **Ruf: −x %**, mit der Zahl der betroffenen Städte, wenn es mehrere sind (`proposal_strings.script.tl:10-51`). Er rechnet von einer vollen Wertung aus.
- Bäume pflanzen oder Felsen setzen hebt nur **Entfernte Bäume** oder **Entfernte Felsen** auf, mit denselben 0,25 % pro Stück. Für die anderen Gründe tut es nichts, bei vollem Ruf auch nicht (`town_util.tl:1146-1156`, `town_util.tl:1548-1559`).
- Die Einstellung Ruf eines neuen Spiels ist **Aus** oder **Ein** (Ein in jeder Voreinstellung). Aus heißt immer volle Wertung (`difficulty_util.tl:44`, `difficulty_util.tl:110`, `town_util.tl:330-333`).
- **Seit 40464** ignoriert eine Stadt mit ausgeschalteter Entwicklung (Sandbox **Stadtentwicklung aktivieren** oder eine Mission) diese Ereignisse: Ihr Ansehen sinkt und steigt nicht. Eine Wertung Sehr schlecht schaltet die Entwicklung nicht aus (`towns.script.tl:359`, `towns.script.tl:416`, `town_eow.script.tl:1037-1038`, `town_development.tl:7-8`).

```engine
Wie schnell der Entfernungsfaktor zwischen einer Stadt und einem entfernten Baum fällt, welches Geländevolumen jede Stadt bekommt, welche Bäume ein Gleis oder eine Straße automatisch entfernt und welche Straßen als Hauptverbindung einer Stadt zählen (und wann eine Fahrt „zu lang“ ist), sind Werte der Engine (getImpactFromDistance, getTerrainBrushVolumeImpact, getTerrainAlignmentImpact, getAutoRemovalEntityImpact, getTownProblems).
```

## Unterbrochene Hauptverbindungen

Eine Hauptverbindung gilt als unterbrochen, wenn das Spiel **Strassenverbindung zwischen Städten wurde unterbrochen** oder **Fahrzeit zwischen Städten ist zu lang** meldet (`town_util.tl:312-314`, `town_warning.script.tl:7-22`). Jede betroffene andere Stadt kostet 1/3, und die Wertung zeigt es **sofort** (`town_util.tl:335-337`):

| Unterbrochene Verbindungen | Ruf höchstens | Wertung | Quelle |
|---|---|---|---|
| 1 | 67 % | Sehr gut | `town_util.tl:901-903` |
| 2 | 33 % | Mittelmässig | `town_util.tl:901-903` |
| 3 | 0 % | Sehr schlecht: die Stadt wächst nicht mehr | `town_util.tl:548-574` |

- Solange die Unterbrechung dauert, wird die Strafe auch Schritt für Schritt über 3 Monate in den gespeicherten Wert geschrieben (`towns.script.tl:208-216`). Nach der Reparatur kommt dieser gespeicherte Teil nur mit der normalen Erholung zurück: eine lange Unterbrechung kostet noch eine Weile Ruf.
- 67 % liegt genau an der Grenze zu Sehr gut: jeder kleine weitere Verlust senkt die Stadt auf Gut.

```tip scripts
**Baue die neue Straße, bevor du die alte abreißt.** Jede unterbrochene Hauptverbindung kostet sofort ein Drittel des Ansehens, und je länger sie dauert, desto länger dauert die Erholung.
```

## Wie er zurückkommt

- **Von selbst**: eine Stufe (1/6) alle 3 Monate Spielzeit (360 s), jeden Monat (120 s) während einer Marketingkampagne (`towns.script.tl:192-206`). Bei Kalendertempo ×1 sind das etwa **67 %** pro Jahr, **200 %** mit Kampagne: von 0 % wieder voll in etwa 1,5 Jahren. Das Stadtfenster zeigt **Jährliche Aufwertung** 33 % und 100 %: feste Texte, die Hälfte des echten Tempos (`town_react_util.tl:1067`). Gemessen an einer Teststadt: eine Stufe alle 358 s, alle 120 s mit Kampagne.
- Die Erholung verteilt den Gewinn auf alle Gründe; sie geht nie über die noch offenen Unterbrechungen hinaus (`town_util.tl:1567-1605`).
- **Feierlichkeiten** geben **+50 %** für den ersten Passagier, der in einer Stadt in eine deiner Linien steigt, +50 % für die erste Fracht an eine Stadt, +50 % bei jedem Stufenaufstieg der Stadt und +20 % für die nächste Stadt bei der ersten Fracht an jede Industrie (`celebrations.script.tl:181-273`). Die Meldung endet dann mit **Ruf in Stadt verbessert.** oder **Ruf in … verbessert.** (`celebration_react_util.tl:63-75`). Sie zählen nur, wenn der Ruf unter dem liegt, was die unterbrochenen Hauptverbindungen noch erlauben (voll minus 1/3 pro unterbrochene Verbindung), und die Einstellung Ruf auf Ein steht, und nicht in Kampagnenmissionen (`celebrations.script.tl:79-93`, `celebrations.script.tl:140-142`).
- **Stadt versorgen** gibt bei Annahme entweder einen Geldvorschuss oder +5 % bis +20 % × Risikofaktor, zufällig gezogen (`deliver_cargo_town.script.tl:203-206`, `deliver_cargo_town.script.tl:226-228`). Wie jeder Gewinn entfernt das nur bestehende Verluste (`towns.script.tl:418-424`).

## Marketingkampagne

| Was | Wert | Quelle |
|---|---|---|
| Preis | 10 M × Jahresfaktor: 4 M im Jahr 1900 bis 25 M im Jahr 2020, auf 1 M gerundet | `marketing_campaign_tool.script.tl:9-14` |
| Braucht | eine Genehmigung aus den Firmenboni | `marketing_campaign_tool.script.tl:83-95`, `company.script.tl:417-424` |
| Dauer | ein Jahr | `marketing_campaign_tool.script.tl:136` |
| Ruf | Erholung ×3 (≈ 200 % pro Jahr, das Fenster zeigt 100 %); **kein** sofortiger Gewinn | `towns.script.tl:197`, `town_util.tl:834-843` |
| Einwohner | deine Linien in dieser Stadt zählen als halb so teuer, wenn Einwohner wählen, wie sie reisen | `marketing_campaign_tool.script.tl:137`, `towns.script.tl:500-522` |

```engine
Das Skript rechnet 360 Sekunden Spielzeit pro Stufe (120 mit Kampagne), mit einem Monat aus 30 Tagen zu 4 Sekunden. Die Erholung folgt der Spielzeit: bei langsamerem Kalender dauert ein Kalenderjahr länger, also kommt pro angezeigtem Jahr mehr zurück. Wie stark die halbierten Linienkosten Einwohner zu deinen Linien bringen, entscheidet die Routenwahl der Engine.
```

## Gut zu wissen

- Achte auf den Bau-Tooltip: zeigt er **Ruf: −x %**, ist ein Tunnel oder eine sanftere Trasse oft billiger als der Ruf.
- Lass nie eine Hauptstraße zwischen zwei Städten unterbrochen: jede kostet sofort −33 %, und drei stoppen die Stadt.
- Eine Marketingkampagne bei vollem Ruf hilft nur deinen Linien, nicht der Wertung. Starte sie direkt nach großen Bauarbeiten, wenn die Erholung etwas aufzuholen hat.
- Der Bonus **Rufwiederherstellung** des großen Hauptquartier-Moduls (+1 %) steht im Reiter Boni, ändert in den Skripten aber nur einen Wert, den keine Wertung liest (`hq_module_l.module.lua:171`, `towns.script.tl:230`, `town_util.tl:746`, `town_util.tl:774`).
- Die Errungenschaft **Ich war es nicht** verlangt eine Stadt, deren Ruf unter 1 % fällt (`achievements.script.tl:295-301`).

```check
official: "Reputation reflects how the town and surrounding nature are treated. Landscaping, removing town buildings and breaking main connections to other towns can lower it, while celebrations and marketing campaigns can improve it. Reputation lost by removing trees can be recovered by planting new ones." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Dieselben Ursachen, dazu entfernte Felsen, Tunnel, das Gelände von Gleisen und Straßen und gescheiterte Subventionen. Jede unterbrochene oder zu lange Hauptverbindung kostet sofort 1/3; drei stoppen die Stadt. Die Erholung beträgt von selbst etwa 67 % pro Jahr und etwa 200 % mit einer Marketingkampagne, doppelt so viel wie das Stadtfenster zeigt (33 % und 100 %); die Kampagne gibt sofort nichts. Bäume pflanzen hebt nur den Verlust durch Bäume auf. Der Bonus Rufwiederherstellung des Hauptquartiers hat in den Skripten keine Wirkung.
result: differs
```
