---
title: Zufriedenheit und Komfort der Passagiere
summary: Wie die Wertung Zufriedenheit der Stadt aus unzufriedenen Reisenden berechnet wird, was jedes Bahnhofsgebäude zum Komfort beiträgt und woher der Fahrzeugkomfort kommt.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | Komfort des Grosses Passagierhauptgebäude
fact: ×2 | Gewicht der Fahrten innerhalb der Stadt
fact: 70 % | unzufriedene Reisende ergeben 0 bei Normal
---

Zufriedenheit ist eine der sechs Wertungen der Stadt. Die Skripte nehmen den Anteil **unzufriedener Reisender** der Stadt und machen daraus eine Wertung. Ob ein einzelner Reisender unzufrieden ist (Wartezeit, Reisezeit, Komfort), entscheidet die Spiel-Engine, nicht die Skripte.

## Die Wertung Zufriedenheit

- Das Spiel zählt die Reisenden der Stadt und wie viele davon unzufrieden sind: Fahrten **innerhalb** der Stadt zählen **doppelt**, Fahrten in die und aus der Stadt einfach, Einwohner wie Besucher (`town_util.tl:420-431`).
- Unter 15 Reisenden zählt das Spiel 15, damit eine kleine Stadt mit wenigen Unzufriedenen nicht sofort ruiniert ist (`town_util.tl:432-435`).
- Der Anteil unzufriedener Reisender wird dann zwischen zwei Grenzen gelegt, die die Einstellung **Zufriedenheitsempfindlichkeit** festlegt: an oder unter der unteren Grenze ist die Wertung voll, an oder über der oberen Grenze 0, dazwischen fällt sie gleichmäßig (`town_util.tl:436-443`).

| Empfindlichkeit | Vorgabe | Volle Wertung bis | Wertung 0 ab | Quelle |
|---|---|---|---|---|
| Aus | - | immer voll | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % unzufrieden | 84 % unzufrieden | `difficulty_util.tl:46` |
| ×0,75 | Einfach | 2,5 % unzufrieden | 77 % unzufrieden | `difficulty_util.tl:112` |
| ×1 | Normal | 0 % unzufrieden | 70 % unzufrieden | `difficulty_util.tl:140` |
| ×1,5 | Schwierig | 0 % unzufrieden | 59 % unzufrieden | `difficulty_util.tl:167` |
| ×2 | Sehr schwierig | 0 % unzufrieden | 49 % unzufrieden | `difficulty_util.tl:194` |
| ×3 | - | 0 % unzufrieden | 34 % unzufrieden | `difficulty_util.tl:46` |

- Beispiel bei Normal: 35 % unzufriedene Reisende ergeben eine Zufriedenheit von 50 %.
- Wie bei den anderen Wertungen bestimmt die niedrigste der sechs das Wachstum der Stadt (siehe [Stadtwachstum](towns.html)).

## Bahnhofskomfort

```diagram station_comfort
```

- Der Komfort einer Station ist **1 + die Summe des Komforts ihrer Gebäude** (`modulesutil.lua:22-31`). Bahnhöfe, Bus- und Straßenbahnstationen, Häfen, Flughäfen und Flugplätze nutzen alle diese Regel (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Die Gebäude addieren sich: ein Grosses Passagierhauptgebäude und ein Grosses Passagiernebengebäude ergeben +45 %.
- Das Baumenü zeigt es als „Komfort: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Gebäude | Komfort | Quelle |
|---|---|---|
| Bahnhof, Hauptgebäude: Kleines · Mittleres · Grosses Passagierhauptgebäude | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Bahnhof, Nebengebäude: Kleines · Mittleres · Grosses Passagiernebengebäude | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Bus- und Straßenbahnstation: Kleines · Grosses Passagiergebäude | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Hafen: Kleines Gebäude · Grosses Gebäude · Hauptgebäude | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- Die Epochen B und C jedes Gebäudes haben denselben Wert wie Epoche A.
- Wie stark der Stationskomfort einen wartenden Passagier zufrieden hält, legt die Engine fest. Spiele, die vor dieser Balance-Änderung erstellt wurden (Versionshinweise 40459 und 40464), behalten die alte Stärke ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); neuere Spiele nutzen einen stärkeren Wert, der nicht in den Skripten steht (unbekannt).

## Fahrzeugkomfort

- Jedes Fahrzeugmodell hat seinen eigenen Komfort. Ein Modell ohne Angabe bekommt einen Standardwert: 0,5 für Züge, Busse und Straßenbahnen, 0,2 für Flugzeuge, 0,7 für Schiffe (`base_mod.lua:46-61`).
- Bei einem Zug nimmt der Balken **Komfort** den niedrigsten Komfort der Teile mit Sitzplätzen; die Lok senkt ihn nicht (`vehicle_store_util.tl:311-314`).
- Ein abgenutztes Fahrzeug verliert Komfort (siehe [Fahrzeuge](vehicles.html)).
- Drei Wahrzeichen geben einer Fahrzeugart ihrer Stadt +25 % Komfort: Schifffahrtsmuseum (Schiffe), Schloss Neuschwanstein (Straßenfahrzeuge), Opernhaus (Züge) (siehe [Wahrzeichen](landmarks.html)).

## Gut zu wissen

- **Überfüllte Stationen**: das Spiel warnt „Station ist überfüllt. Passagiere werden heimgehen." (`overcrowding.script.tl:26-29`).
- Die Ebene Passagierzufriedenheit und das Einwohnerfenster zeigen, wer unzufrieden ist; die Skripte lesen nur die Summen.

```check
official: „Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Wertung aus dem Anteil unzufriedener Reisender, Fahrten innerhalb der Stadt doppelt gezählt, mindestens 15 gezählt; Grenzen durch die Zufriedenheitsempfindlichkeit; Stationskomfort = 1 + Summe seiner Gebäude (je +5 % bis +30 %); warum ein Reisender unzufrieden ist, entscheidet die Engine.
result: refines
```
