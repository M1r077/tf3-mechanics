---
title: Industrien
summary: Produktionsregeln, Lager, Parzellen und Erweiterung, warum eine Industrie nicht wächst oder nicht geboostet ist, wann eine ungenutzte Industrie schließt und wie neue Industrien entstehen.
domain: industries
official: gamemanual:simulation:industriescargos
status: verified
updated: 2026-12-17
game: 40464
fact: 5 Jahre | ohne Verladen oder Verbrauch machen eine Industrie zum Schließungskandidaten
fact: 1,1 % | Chance pro Jahr bei Selten (Standard), dann 730 Tage Countdown
fact: +50–150 % | Bonus der Booster-Fracht, pro Industrie fest
fact: 3 Monate | Bonus pro Charge Booster-Fracht
fact: ×2/3 – ×1,5 | Industrie-Zieldichte: neue Industrien lassen sich nicht abschalten
---

Jede Industrie arbeitet nach **Regeln**: „nimm dies aus den Eingangsbeständen, lege das in die Ausgangsbestände“, eine feste Anzahl Mal pro Jahr. Rohstoffindustrien (Bergwerke, Höfe, Quellen) brauchen keinen Eingang; ihre Größe kommt von ihren **Parzellen**. Zwei Boni können die Produktion vervielfachen: **Booster-Fracht** (nur Rohstoffindustrien) und **Arbeiter**.

## Produktionsregeln

- Eine Regel gibt die verbrauchte und erzeugte Fracht pro Durchlauf an und wie viele Durchläufe pro Jahr: ein Durchlauf dauert ein Jahr ÷ diese Zahl, bei Produktionsregeln um die Boni kürzer (`industry_react_util.tl:51-57`). Der Abschnitt Produktion im Industriefenster zeigt sie als kleine Zahlen.
- Die Zahl **Max.** im Fenster ist: pro Durchlauf × Durchläufe pro Jahr × Größenfaktor (`rule.consumptionFactor`) × die Boni × die Einstellung **Industrieproduktivität**, die letzten beiden nur bei Produktionsregeln (`industry_util.tl:310-379`, `industry_util.tl:357-362`).
- **Industrieproduktivität**: 50 %, 75 %, 100 %, 150 % oder 200 %. Voreinstellungen: Einfach 150 %, Normal 100 %, Schwierig 75 %, Sehr schwierig 50 % (`difficulty_util.tl:41`, `difficulty_util.tl:93`, `difficulty_util.tl:120`, `difficulty_util.tl:148`, `difficulty_util.tl:175`, `mod.script.tl:211-212`).
- Beispiel Stahlwerk: 6 Eisenerz + 6 Kohle → 3 Stahl + 4 Blech, 121,7 Durchläufe pro Jahr: 730 Eisenerz und 730 Kohle → 365 Stahl und 487 Blech (`steel_mill.con.lua:46-74`). Fehlt ein Eingang, steht die Regel.
- Die Konservenfabrik hat zwei Regeln: Fisch + Blech oder Fleisch + Blech (`food_factory.con.lua:46-77`).

```engine
Die Engine führt die Regeln aus. Sie kann einen Durchlauf verlängern: der Tooltip zeigt dann „(+ … aufgrund der Lieferzeit)“ (`industry_react_util.tl:61-76`). Wann und um wie viel steht nicht in den Skripten, daher kann die echte Produktion unter Max. bleiben.
```

## Lager

- Jede Fracht hat ihr eigenes Lager mit Grenze: z. B. hält ein Kohlebergwerk 100 Werkzeuge und 400 Kohle, ein Stahlwerk 800 Eisenerz, 800 Kohle, 400 Stahl und 500 Blech (`coal_mine.con.lua:47-70`, `steel_mill.con.lua:46-74`).
- Lager verfallen nie (`industryutil.lua:40-44`): Fracht wartet so lange wie nötig.
- Ein volles Ausgangslager stoppt die Produktion nicht: der Überschuss wird vernichtet (offizielles Wiki). Das Diagramm **Güterfluss** zeigt **Verbraucht**, **Produziert** und **Vernichtet** (`industry_eow.script.tl:807-819`).
- Mit dem Bauparameter **Eingang** auf Aus verlieren die Regeln ihre Eingänge und die Industrie hat keine Eingangsbestände (`industryutil.lua:321-329`, `industryutil.lua:425-429`, `industryutil.lua:474-484`).

## Parzellen und Erweiterung

- Rohstoffindustrien und der Viehzuchtbetrieb haben **Parzellen** (Felder, Schächte, Bohrtürme). Ihre Stufe ist ihre Zahl an Parzellen (`industryutil.lua:647-662`).
- Die Regel wächst mit den Parzellen: Produktion pro Durchlauf × Parzellen ÷ **alle Parzellen dieses Industrietyps**, gerundet, mindestens 1. Die Eingänge sinken im gleichen Anteil, aufgerundet, mindestens 1, aber gar nicht, wenn eine Produktion ihre volle Menge behält (etwa eine Produktion von 1, die nicht tiefer gehen kann); Booster-Regeln werden nie gekürzt (`industryutil.lua:267-301`). Ein Kohlebergwerk (8 Parzellentypen) mit 4 Parzellen macht 8 statt 16 Kohle pro Durchlauf.
- Jede Industrie erhält ein Maximum: zufällig zwischen der Hälfte und allen Parzellen, oder Klein / Mittel / Groß (50 / 75 / 100 %) mit dem Parameter **Industriegrösse** (`industryutil.lua:564-582`). Ein Bergwerk mit Maximum 5 von 8 erreicht nie die volle Regel.
- Bei Mittel gilt: ergeben 75 % gerundet alle Parzellen, ist das Maximum alle Parzellen minus eine (`industryutil.lua:568-571`). Eine neue Industrie startet mit den Parzellen, die die Engine beim Platzieren baut; ihre Stufe wird daraus gesetzt (`industryutil.lua:647-662`).
- Jedes halbe Jahr **Spielzeit** kann das Spiel **eine Parzelle** hinzufügen (`industries_config.res.lua:5`, `industries.script.tl:308-314`). Es ist ein halbes Standardjahr, die Kalendergeschwindigkeit ändert die Häufigkeit also nicht (siehe [Spielzeit und Kalender](time.html)).
- Die Chance ist (Wertung − 25 %) ÷ 50 %, mit Wertung = Produktionswertung × dem Anteil der Produktion, den du abtransportierst (höchstens 1): 25 % oder weniger nie, 75 % oder mehr immer (`industries.script.tl:315-326`).
- Eine Industrie, deren Fracht du nicht abtransportierst, **wächst also nie**. Fabriken haben keine Parzellen und wachsen nie.
- Am Maximum zeigt das Fenster **Maximale Industrieerweiterung erreicht.**; stehen Gebäude, Gleise oder Straßen im Weg, **Industrieerweiterung ist blockiert.** (`industry_react_util.tl:588-602`, `industries.script.tl:69-94`). Kein Skript entfernt Parzellen; laut offiziellem Wiki senken abgerissene Parzellen die Produktion.
- Das Spielskript überspringt Industrien in deinem Besitz, Industrien mit manueller Entwicklung und Industrien im Schließungs-Countdown: sie bekommen von ihm nie eine Parzelle (`industries.script.tl:252-257`, `industries.script.tl:291-307`).
- Jede Industrie bekommt ab 1940 ein neues Aussehen (die Ölplattform ab 1950). Ist das Jahr erreicht, baut ein erfolgreicher Wachstumswurf sie im neuen Aussehen neu, statt eine Parzelle hinzuzufügen (`industries.script.tl:16-34`, `industries.script.tl:328-338`). Vor diesem Jahr behält sie die alten Straßen, und die Ölplattform hat keinen Hubschrauberhalt (`industryutil.lua:49-62`, `industryutil.lua:163-166`).

Beispiel **Holzfällerlager**: 20 Parzellen, 8 Holz pro Durchlauf, 30,4 Durchläufe pro Jahr (`forest.con.lua:57-69`, `forest.con.lua:78-101`). Pro Durchlauf macht es 8 × Parzellen ÷ 20, gerundet, mindestens 1 (`industryutil.lua:273-283`):

| Parzellen (Stufe) | Holz pro Durchlauf | Holz pro Jahr (Max., ohne Boni, Produktivität 100 %) |
|---|---|---|
| 1–3 | 1 | 30 |
| 4–6 | 2 | 61 |
| 7–8 | 3 | 91 |
| 9–11 | 4 | 122 |
| 12–13 | 5 | 152 |
| 14–16 | 6 | 183 |
| 17–18 | 7 | 213 |
| 19–20 | 8 | 243 |

Die Produktion wächst in Stufen: eine neue Parzelle erhöht die Produktion nicht immer.

## Warum wächst meine Industrie nicht?

```diagram ind_growth
```

1. **Fracht nicht abtransportiert**: die Wertung zählt den Anteil der Produktion, der in deine Fahrzeuge verladen wird. Bei einer Produktionswertung von 100 % gibt ein Abtransport von 25 % oder weniger keine Chance, 50 % eine Chance von der Hälfte, 75 % oder mehr jedes halbe Jahr eine Parzelle.
2. **Am Maximum**: **Maximale Industrieerweiterung erreicht.** Das Maximum wird beim Bau gezogen (Hälfte bis alle Parzellen) und ändert sich nie.
3. **Blockiert**: **Industrieerweiterung ist blockiert.** Entferne Straßen, Gleise oder Gebäude am Platz der nächsten Parzelle (im Fenster angezeigt).
4. **Keine Rohstoffindustrie**: Fabriken haben keine Parzellen.
5. **Schließungs-Countdown**, in deinem Besitz oder manuelle Entwicklung: kein Wachstum durch das Skript (oben).
6. **Keine Produktion**: eine Industrie, die im Jahr nichts produziert, wird übersprungen (`industries.script.tl:315-318`).

```tip scripts
**Damit eine Mine oder ein Hof wächst, transportiere mindestens 75 % der Produktion ab und halte die Produktionsbewertung hoch.** Die Chance nutzt Produktionsbewertung × abtransportierter Anteil: bei 25 % oder weniger kein neues Grundstück; ab 75 % mit 100 % Produktionsbewertung eines pro Halbjahr, bis zum Maximum.
```

```engine
Die Produktionswertung (getProductionRating), die jährliche Produktion und die abtransportierte Menge (getCargoOutputPerYear, getCargoShippedPerYear) und wohin eine neue Parzelle kommt (makeIndustryExtendProposal) sind Werte der Engine.
```

## Booster-Fracht

Die 13 Rohstoffindustrien haben eine zweite Regel, den **Booster**: er nimmt 4-mal pro Jahr eine Charge Booster-Fracht aus dem Eingangslager und gibt einen Bonus, solange er läuft.

| Industrie | Parzellen | Bei voller Größe, pro Jahr | Booster-Charge (4 pro Jahr) | Quelle |
|---|---|---|---|---|
| Lehmgrube | 8 | 365 Lehm | 12 Werkzeuge | `clay_pit.con.lua:45-85` |
| Kohlebergwerk | 8 | 320 Kohle | 13 Werkzeuge | `coal_mine.con.lua:47-88` |
| Baumwollplantage | 21 | 274 Wolle | 17 Dünger | `cotton_farm.con.lua:45-101` |
| Bauernhof | 20 | 274 Getreide + 183 Gemüse | 17 Dünger | `farm.con.lua:47-109` |
| Fischzucht | 18 | 263 Fisch | 12 Werkzeuge | `fishing_grounds.con.lua:47-104` |
| Holzfällerlager | 20 | 243 Holz | 15 Maschinen | `forest.con.lua:47-102` |
| Eisenerzbergwerk | 8 | 365 Eisenerz | 15 Maschinen | `iron_ore_mine.con.lua:47-87` |
| Ölplattform | 9 | 365 Rohöl | 12 Maschinen | `oil_platform.con.lua:49-100` |
| Ölquelle | 14 | 548 Rohöl | 15 Maschinen | `oil_well.con.lua:47-97` |
| Steinbruch | 7 | 365 Stein | 12 Werkzeuge | `quarry.con.lua:47-86` |
| Gummiplantage | 23 | 365 Gummi | 17 Dünger | `rubber_farm.con.lua:44-105` |
| Sandbaggerschiff | 9 | 365 Sand | 15 Maschinen | `sand_excavator.con.lua:47-95` |
| Sandgrube | 8 | 365 Sand | 12 Werkzeuge | `sand_pit.con.lua:47-87` |

- Der Bonus wird einmal pro Industrie gezogen: **+50 % bis +150 %**, auf 1 % gerundet (`industryutil.lua:436-447`). Der Abschnitt Booster zeigt ihn als „+X %“ (`industry_util.tl:428-434`). Mit dem Parameter **Boost-Faktor** ist er stattdessen +50 %, +75 %, +100 %, +125 % oder +150 % (`industryutil.lua:331-341`).
- Das Fenster zeigt den Booster aktiv, solange seine letzte Charge läuft (3 Monate), oder sobald das Lager eine volle Charge enthält (`industry_util.tl:55-91`).
- Die Charge schrumpft **nicht** mit den Parzellen: ein kleines Bergwerk braucht so viele Werkzeuge wie ein großes (`industryutil.lua:269-271`).
- Beide Boni multiplizieren sich: Produktion × Arbeiterfaktor × (1 + Booster-Bonus) (`industry_util.tl:42-104`).

## Der Arbeiterbonus

Die Hälfte der Arbeitsplätze (zum Beispiel 10 von 20) muss mit Einwohnern besetzt sein, die in den letzten 2 Jahren **mit deinen Personenlinien angekommen** sind (`industry_productivity_util.tl:3`, `industry_productivity_util.tl:35-48`, `industry_productivity_util.tl:74`). Der Faktor ist zufällig zwischen ×1,5 und ×2,5, pro Industrie fest; ein Gebäude kann einen eigenen festlegen (`industry_productivity_util.tl:58-72`). Nur zugeteilte Arbeiter zählen nicht. Details: [Arbeiter und Arbeiterbonus](workers.html).

## Warum ist meine Industrie nicht geboostet?

1. **Keine Rohstoffindustrie**: Fabriken haben keine Booster-Regel, nur den Arbeiterbonus (`steel_mill.con.lua:64-73`).
2. **Charge unvollständig**: das Lager muss eine volle Charge enthalten, z. B. 13 Werkzeuge für ein Kohlebergwerk. Unter 4 Chargen pro Jahr (52 Werkzeuge) stoppt der Bonus zwischen den Lieferungen.
3. **Falsche Fracht**: Werkzeuge, Maschinen oder Dünger je nach Industrie (Tabelle oben).
4. **Arbeiter**: zugeteilt reicht nicht; der Abschnitt Booster zählt Ankünfte („12/10“) (`industry_react_util.tl:617-654`). Siehe [Arbeiter und Arbeiterbonus](workers.html).

```tip scripts
**Für einen Booster ohne Pause liefere mindestens 4 volle Ladungen im Jahr** (52 Werkzeuge für eine Kohlemine). Jede Ladung hält den Bonus 3 Monate.
```

## Wann schließt eine ungenutzte Industrie?

```diagram ind_closure
```

Die Prüfung läuft alle 100 Updates für jede Industrie (`industries.script.tl:242-243`):

1. **Kandidat**: keine Fracht in ein Fahrzeug **verladen** und keine **verbraucht** für **5 Jahre** (ab dem Bau, falls nie) (`industry_spawn_util.tl:8-34`, `industries_config.res.lua:6`). Nur Produzieren zählt nicht.
2. **Zufall**: Ein Kandidat wird bei jeder Prüfung mit einem Teil der jährlichen Chance der Einstellung **Häufigkeit von Industrieschliessungen** gezogen (Tabelle unten), sodass es übers Jahr diese Chance ergibt (`industries.script.tl:242-243`, `industries.script.tl:264-275`).
3. **Countdown**: die Meldung **Industrieschliessung** erscheint, mit 2 Jahren (730 Tagen) Frist (`industries_config.res.lua:7`, `industry_close.script.tl:53-68`). Danach wird die Industrie mit ihren eigenen Straßenstücken entfernt (`industries.script.tl:291-299`, `industries.script.tl:373-382`, `industry_util.tl:560-601`).
4. **Gerettet**: ein einziges Verladen oder ein Verbrauch während des Countdowns bricht ihn ab (`industries.script.tl:278-281`). Eine angenommene Subvention **Industrie beliefern** oder **Transportiere Arbeiter** für sie bricht den Countdown ab, solange die Subvention läuft (`subvention_util.tl:473-484`, `subvention_util.tl:478-483`). Der 5-Jahres-Test wird nicht zurückgesetzt (`industry_spawn_util.tl:21-25`): Wird nichts verladen oder verbraucht, kann die Industrie später erneut markiert werden.

```tip scripts
**Meldung Industrieschliessung? Ein einziges Verladen oder eine Lieferung in den 730 Tagen bricht sie ab.** Eine angenommene Subvention Industrie beliefern oder Transportiere Arbeiter für diese Industrie bricht sie ab, solange die Subvention läuft; verlade trotzdem weiter: Der 5-Jahres-Test wird nicht zurückgesetzt.
```

| Häufigkeit von Industrieschliessungen | Chance pro Jahr als Kandidat | Hälfte der Kandidaten markiert nach | Voreinstellung | Quelle |
|---|---|---|---|---|
| Nie | 0 | nie | Einfach | `difficulty_util.tl:94` |
| Selten (Standard) | 1,1 % | etwa 63 Jahren | Normal | `difficulty_util.tl:121` |
| Manchmal | 2,2 % | etwa 32 Jahren | Schwierig | `difficulty_util.tl:149` |
| Oft | 4,4 % | etwa 16 Jahren | – | `difficulty_util.tl:37` |
| Sehr oft | 8,8 % | etwa 8 Jahren | Sehr schwierig | `difficulty_util.tl:176` |

Die Chance ist 0,011 pro Jahr × 0, 1, 2, 4 oder 8 (`mod.script.tl:184`, `mod.script.tl:217-218`, `difficulty_util.tl:37`). Industrien in deinem Besitz schließen nie, ebenso wenig Industrien mit manueller Entwicklung; solange Schließungen pausiert sind (im Grundspiel nur während des Tutorials), beginnt keine und ein laufender Countdown wird abgebrochen (`industries.script.tl:252-260`, `mission_sim.script.tl:825`, `mission_sim.script.tl:861`).

```engine
Was als „verladen“ und „verbraucht“ zählt (die Logs itemsLoaded und itemsConsumed, z. B. ob Booster-Fracht zählt), das Flag manualDevelopment und warum Industrien mit Depot ausgenommen sind (`industries.script.tl:284-290`), liegt in der Engine. Ebenso, was die Engine mit einer Booster-Regel ohne Eingang macht (Eingang aus).
```

## Neue Industrien

Das Spielskript fordert neue Industrien an, die Engine platziert sie. Die Benachrichtigung ist **New Industry Founded**: "A visionary entrepreneur smells an opportunity for profit and has founded {industry}." (`industry_spawn.script.tl:19-21`); ihr Typ heißt **Industry Founded** (`industry_spawn.res.lua:6`).

- **Jedes halbe Standardjahr** fordert das Skript eine neue Industrie an, außer neue Industrien sind aus (Karteneditor) (`industries_config.res.lua:8`, `industries.script.tl:129-137`, `industries.script.tl:347-351`).
- **Welcher Typ**: Die Engine gibt pro Typ eine Zielzahl. Das Skript schiebt sie zur Hälfte auf die Zahl dieses Typs, die du wirklich nutzt (in den letzten 5 Jahren beladen oder verbraucht, nach Größe gezählt), und behält die Typen darunter, den am meisten fehlenden zuerst (`industries_config.res.lua:10`, `industry_spawn_util.tl:82-90`, `industry_spawn_util.tl:124-164`). Typen, die Städte oder Wahrzeichen brauchen, kommen zuerst, und ein benötigter Typ, der auf der Karte fehlt, vor allen anderen (`industry_spawn_util.tl:229-272`).
- **Neuer Bedarf**: Alle 3 Standardtage vergleicht das Skript, was Städte und Wahrzeichen brauchen. Jede Änderung reiht 5 weitere Anfragen ein, eine alle 3 Tage, die nur benötigte, auf der Karte fehlende Typen gründen (`industries_config.res.lua:9`, `industries.script.tl:143-191`).
- **Nach einer Schließung** kann derselbe Typ ein halbes bis ein ganzes Jahr nicht gegründet werden (`industry_spawn_util.tl:3-4`, `industry_spawn_util.tl:92-111`, `industries.script.tl:300-304`).
- Fehlt kein Typ, wird nichts gegründet; den Ort wählt die Engine (`industry_spawn_util.tl:283-285`, `industries.script.tl:124`).

Was die Skripte der Engine geben (`mod.script.tl:140-145`, `mod.script.tl:179-181`, `mod.script.tl:209-210`):

| Config-Wert | Wert | Bedeutung |
|---|---|---|
| spawnTargetTimeSpan | 50 × 365,25 Standardtage | „Zielzeit“ genannt: 50 Standardjahre Spielzeit |
| spawnProbabilityExponent | 3,0 | Exponent der Entstehungschance (Formel in der Engine) |
| spawnIndustries | aus im Karteneditor, an im Spiel | keine neuen Industrien im Karteneditor |
| industryDensity | 1 × **Industrie-Zieldichte** | die Zielzahl an Industrien |
| maxNumberPerArea, absoluteMinimum | 0,8 pro km² (0,64 auf Konsolen), 24 | eine Grenze pro Fläche und ein Minimum (ihre Verwendung liegt in der Engine) |

**Industrie-Zieldichte** („Passe die langfristige Anzahl und Dichte der Industrien auf der Karte an.“): 5 Stufen, ×2/3, ×5/6, ×1, ×1,2, ×1,5 (`difficulty_util.tl:55`, `difficulty_util.tl:85`).

- Sie steht in den erweiterten Einstellungen, Teil Wirtschaft (`advanced_settings.tl:287-291`), und gehört nicht zu den Voreinstellungen Einfach … Sehr schwierig (`difficulty_util.tl:90-199`).
- Im Menü für ein neues Spiel setzt **Industriedichte** (die Industrien zu Beginn, dieselben 5 Faktoren) die **Industrie-Zieldichte** auf dieselbe Stufe (`new_game_or_map_settings_page.tl:159-166`, `new_game_react_util.tl:288-296`). Ändere die Zieldichte danach in den erweiterten Einstellungen, wenn beide verschieden sein sollen.
- **Keine Einstellung schaltet sie ab**: die niedrigste Stufe ist ×2/3. Nur der Karteneditor hat keine neuen Industrien. Mods können es.
- Tempo: die Zielzeit ist in Standardtagen, wie alle Spielzeit-Regeln, daher sollten Kalendergeschwindigkeit und ein pausierter Kalender sie nicht bremsen. Gemessen bei pausiertem Kalender: in 1.809 s Spielzeit erschienen 3 neue Industrien, 760 s und 728 s auseinander; ein pausierter Kalender stoppt sie also nicht. Gemessen mit [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) in 3 Spielen (etwa 500 neue Industrien): neue Industrien kamen bei jeder Kalendergeschwindigkeit (×4, ×1, ×0,5, ×0,25) etwa **730 s** Spielzeit auseinander. Das sind etwa 45 Kalendertage bei ×0,25 und 2 Jahre bei ×4. Diese Messungen stammen aus 40444, bevor das Skript übernahm; 730 s liegt nahe an einem halben Standardjahr (720 s bei 4 s pro Tag), dem neuen Abstand (abgeleitet).
- Prospektion nach Ressourcen (unten) nutzt denselben Engine-Aufruf mit einer Stadt, eine Entstehung „nahe einer Stadt“ gibt es also in der Engine (`company.script.tl:203`). Das Tutorial nutzt sie auch (`tutorial_init.tl:23-24`).

```engine
Wie die Engine die Zielzahl pro Typ festlegt (Industry Target Density, Kartenfläche, Städte), wohin eine neue Industrie kommt und ob die 50 Jahre Zielzeit und der Exponent 3 noch genutzt werden, liegt in der Engine. Kein Skript erklärt, warum mehrere Industrien eines Typs dicht beieinander entstehen können („neun Kohlebergwerke nebeneinander“).
```

### Prospektion nach Ressourcen

Der Firmen-Perk **Prospektion nach Ressourcen** sucht eine neue Industrie dieser Ressource nahe einer Stadt, die du wählst: ein Versuch pro Monat, mit einer Chance von 20 % steigend bis 60 %, 6 Monate lang (`company_util.tl:14-17`, `company.script.tl:300-308`, `company.script.tl:131-143`). Hat die Ressource mehrere Industrietypen, werden sie in zufälliger Reihenfolge versucht (`company.script.tl:186-207`). Scheitern alle Versuche, kommt die Genehmigung zurück (`company.script.tl:107-111`).

## Gut zu wissen

- Transportiere von jeder Rohstoffindustrie ab, die wachsen soll: nicht abtransportierte Produktion blockiert die Erweiterung, egal welche Boni.
- Gib Booster-Fracht den größten Bergwerken und Höfen: die Charge kostet gleich viel, der Bonus wächst mit den Parzellen.
- Lager verfallen nicht: du kannst Booster-Fracht im Voraus liefern, bis zur Lagergrenze (100).
- Boni erhöhen Lärm und Verschmutzung: ein Kohlebergwerk geht von 10 Verschmutzung auf 15 mit einem Bonus und 20 mit zwei (`coal_mine.con.lua:99-117`).
- Weniger neue Industrien: stelle die **Industrie-Zieldichte** in den erweiterten Einstellungen auf die niedrigste Stufe; auf null lässt sie sich nicht setzen.
- Bei der Standardeinstellung schließt eine ungenutzte Industrie selten; bei Sehr oft lade ab und zu etwas.

```check
official: "No goods have been consumed/produced in the last 10 years. No goods have been shipped from this industry in the last 10 years. [...] For abandoned industries there is a countdown of 730 days before the industry is effectively closed." ([Industries and Cargo](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:industriescargos))
scripts: 5 Jahre, nicht 10, und Produktion zählt nicht: nur in ein Fahrzeug verladene oder verbrauchte Fracht. Nach den 5 Jahren ist die Industrie nur Kandidat: jedes Jahr wird sie mit einer Chance von 1,1 % (Selten) bis 8,8 % (Sehr oft) markiert. Der Countdown dauert wie angegeben 730 Tage. Booster-Fracht gibt +50 % bis +150 % pro Industrie, in Chargen, die 3 Monate halten. Neue Industrien: keine An/Aus-Einstellung, nur Industrie-Zieldichte ×2/3 bis ×1,5; keine im Karteneditor.
result: differs
```
