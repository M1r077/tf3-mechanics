---
title: Erfolge
summary: Was das Spielskript für jeden Erfolg des freien Spiels prüft und wann, welche nur Fahrzeuge, Fracht und Tiere des Grundspiels zählen und welche Prüfungen der Engine überlassen sind.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | Erfolge, die das Spielskript selbst freischaltet
fact: 500 m | Höhe des ersten Wagens eines Zuges an einem Halt für Zwischenstopp am Gipfel
fact: < 1 % | Ruf der Stadt für Ich war es nicht
fact: 10 | Wahrzeichen, die dieselbe nächste Stadt haben müssen, für Zentralisiert
---

Das offizielle Wiki listet 41 Erfolge. Das Spielskript (`achievements.script.tl`) schaltet **17** davon selbst frei und speist **9 spielübergreifende Zähler**; die anderen (Kampagne, Wetter, Stadtgrösse, Lagerhaus, Zinsen, Booster, Autos, 1900-2000, Dampf in den 2000ern) werden anderswo geprüft, von der Engine oder der Plattform. Jede Prüfung fragt zuerst die Engine, ob der Erfolg noch freigeschaltet werden kann; ob Mods oder Einstellungen ihn sperren, wird dort entschieden (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Vom Skript geprüfte Erfolge

| Erfolg | Was das Skript prüft | Quelle |
|---|---|---|
| **Paket angekommen** | eine Frachteinheit erreicht ihr Ziel | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **Im Auftrag von** | eine Subvention abgeschlossen | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Subventionsserie** | 10 Subventionen abgeschlossen ohne eine gescheiterte dazwischen; eine gescheiterte Subvention setzt den Zähler auf 0 zurück | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Hausmeister** | die Lieferbewertung einer Stadt wechselt zu **Ausgezeichnet** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Stadtentwicklung** | eine Stadt steigt eine Stufe auf | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Gestiegene Nachfrage** | eine Stadt bekommt eine Nachfrage nach einem neuen Frachttyp | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **Ich war es nicht** | der Ruf einer Stadt **sinkt** unter **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Beförderung** | das Unternehmen steigt einen Rang auf | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **Karriereleiter** | das Unternehmen erreicht den höchsten Rang | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Landschaftsgärtner** | du setzt Bäume, und nur Bäume, in einem Bau (nichts entfernt, nicht durch Aufforstung) | `achievements.script.tl:413-444` |
| **Perfektionist** | dieselbe Station wird abgerissen, neu gebaut, abgerissen und neu gebaut, in dieser Reihenfolge, ohne dass dazwischen eine andere Station gebaut oder entfernt wird | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Zentralisiert** | mindestens 10 Wahrzeichen, dein Hauptquartier eingeschlossen, haben dieselbe nächste Stadt | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Zwischenstopp am Gipfel** | einer deiner Züge kommt an einem Halt an, mit seinem ersten Wagen höher als **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Offshore** | einer deiner Hubschrauber kommt an einem Halt einer Ölplattform an | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Museumsflotte** | jedes Schiffsmodell des Grundspiels fährt gleichzeitig auf einer deiner Schiffslinien | `achievements.script.tl:825-866` |
| **Begegnung der dritten Art** | du klickst auf ein UFO | `achievements.script.tl:883-896` |
| **Zeitnehmer** | du änderst die Tageszeit von Hand | `achievements.script.tl:929-934` |

- **Perfektionist** zählt nur einen Bau, der eine ganze Station hinzufügt oder entfernt: ein Gleis oder ein Modul zu einer Station hinzuzufügen zählt nicht (`achievements.script.tl:335-336`).
- **Zentralisiert** zählt jedes Wahrzeichen, wenn es fertig ist, für die Stadt, die ihm in diesem Moment am nächsten ist; ein abgerissenes Wahrzeichen fällt aus der Zählung, und das Hauptquartier wechselt beim Ausbau zu seiner neuen nächsten Stadt (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). Geprüft wird bei jeder Änderung der Zahl einer Stadt, also schaltet auch eine Stadt mit schon 10 oder mehr den Erfolg frei (`achievements.script.tl:806`).
- **Museumsflotte** wird nur geprüft, wenn ein Schiffsmodell, das noch nie gehalten hat, an einem Halt ankommt; es schaut auf die Fahrzeuge deiner Schiffslinien, nicht auf Schiffe im Depot (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **Ich war es nicht** braucht den Ruf, keine andere Bewertung: siehe [Ruf der Städte](reputation.html).

```tip scripts
Zwischenstopp am Gipfel prüft die Höhe des ersten Wagens, wenn der Zug hält, nicht die Höhe des Bahnhofsgebäudes. Baue den Bahnhof auf einem Berg über 500 m und lass einen Zug dorthin fahren.
```

## Spielübergreifende Zähler

Diese laufen von Spiel zu Spiel weiter (die Plattform speichert sie). Das Skript sendet nur, was sich seit der letzten Prüfung geändert hat.

| Zähler | Erfolg | Was zählt | Quelle |
|---|---|---|---|
| Streckenlänge | **Rund um die Welt** | der Zuwachs der Gesamtlänge im Logbuch (in km); beim Abreissen wird nichts abgezogen | `achievements.script.tl:593-605` |
| Bevölkerung | **Weltbevölkerung** | der Zuwachs der Bevölkerung der Karte, ab der Bevölkerung beim Laden des Spiels | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Passagiere | **Passagierpionier** | Passagiere, die eine Fahrt auf einer deiner Linien beendet haben | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Fracht | **Frachtpionier** | gelieferte Frachteinheiten | `achievements.script.tl:625-631` |
| Klimazonen | **Tycoon der Tycoons** | die Klimazone der Karte, wenn das Unternehmen dort den höchsten Rang erreicht | `achievements.script.tl:633-649` |
| Einnahmen | **Böses Geld** | deine aufsummierten Einnahmen, in Milliarden | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Frachttypen | **Vertriebsmeister** | jeder Frachttyp des Grundspiels einmal geliefert | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Fahrzeuge | **Geniesser** | jedes Fahrzeugmodell des Grundspiels, das einmal an einem Halt ankommt | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Tiere | **Tierfreund** | jedes Tier des Grundspiels, auf das du einmal klickst | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Fahrzeuge, Fracht und Tiere aus Mods zählen nie für diese Zähler: nur Dateien des Grundspiels (`::/vehicle`, `::/cargos`, `::/animal`) werden genommen (`achievements.script.tl:16-26`).
- Für Geniesser muss ein Fahrzeug **an einem Halt** einer Linie **ankommen**; es zu kaufen reicht nicht.

```engine
Ob ein Erfolg noch freigeschaltet werden kann (isAchievementUnlockable), ob die Zähler abgeschaltet sind (areStatsDisabled), die Ziele jedes Zählers und die 24 Erfolge, die nicht im Skript stehen, werden von der Engine und der Plattform behandelt. Das offizielle Wiki sagt, dass Erfolge mit nicht kosmetischen Mods oder mit Spieleinstellungen abseits der Standardwerte im Allgemeinen nicht verfügbar sind.
```

## Mods und Erfolge

Mods zu benutzen schaltet Erfolge **nicht** von selbst ab. Zwei Dinge entscheiden: ob jeder aktive Mod als **kosmetisch** markiert ist und ob die Spieleinstellungen auf den Standardwerten bleiben.

- Jeder Mod hat in seiner `mod.json` ein Kennzeichen `cosmetic`. Die API-Dokumentation des Spiels (Ordner `api/tealdef`, Feld `ModDesc.cosmetic`) sagt: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing" (rein kosmetische Mods erlauben weiterhin Erfolge).
- Die offiziellen DLCs und Kampagnenmissionen sind ebenfalls Mods, und alle sind als kosmetisch markiert (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- Auf der Seite für ein neues Spiel und auf der Ladeseite fragt das Spiel, ob die Liste der aktiven Mods noch Erfolge erlaubt (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). Falls nicht, zeigt ein gelbes Label neben der Schwierigkeit **"Achievements cannot be earned (…)."** (Erfolge können nicht erzielt werden), mit dem Grund in Klammern: **added mods** (Mods hinzugefügt), **created with mods** (mit Mods erstellt, das Kennzeichen unten) oder **foreign savegame** (Spielstand eines anderen Nutzers) (`savegame_react_util.tl:923-969`).
- Jeder Spielstand hat außerdem ein eigenes Kennzeichen (`achievementsEarnable`). Ist es aus, zeigt die Ladeseite ebenfalls dieses gelbe Label, egal welche Mods du jetzt wählst (`savegame_react_util.tl:934-935`). Nur ein Mod, der Erfolge wieder erzwingt, wird erneut geprüft (`savegame_react_util.tl:938-939`).
- Die Spieleinstellungen (Schwierigkeit und die anderen Spielparameter) sind ein zweiter Grund: Bei Werten abseits der Standardwerte wird die Schwierigkeit als **Custom** (benutzerdefiniert) angezeigt (`difficulty_util.tl:201-229`), und laut offiziellem Wiki sind Erfolge dann nicht verfügbar.

Ein Spiel nur mit kosmetischen Mods und Standardeinstellungen kann also weiterhin Erfolge erzielen. Ein einziger nicht kosmetischer Mod oder Einstellungen abseits der Standardwerte reichen, um sie zu sperren, und ein einmal gesperrter Spielstand bleibt gesperrt.

```engine
Welche Einstellungen genau als „abseits der Standardwerte“ zählen und wann das Kennzeichen des Spielstands gesetzt wird, entscheidet die Engine: nicht in den lesbaren Dateien.
```

```tip scripts
Die Regel des Spiels ist klar: Erfolge bedeuten nur etwas, wenn alle nach denselben Regeln spielen; wozu sonst das Ganze? Ein Erfolg, der mit gebogenen Regeln erzielt wurde, ist eigentlich kein Erfolg. Die Skripte sperren sie, sobald ein nicht kosmetischer Mod aktiv ist, und ein Spielstand bleibt gesperrt, wenn er es einmal war. Du musst nicht jeden Mod prüfen: Wird das gelbe Label neben der Schwierigkeit angezeigt, sind Erfolge aus; wenn nicht, zählen sie. Eine gute Spielweise: Erziele die Erfolge mit Standardeinstellungen und nur kosmetischen Mods, und nutze getrennte freie oder Sandbox-Spiele für Gameplay-Mods und eigene Einstellungen.
```

## Gut zu wissen

- Jeder „erstes Mal“-Erfolg wird gegen die vorherige Prüfung geprüft: er braucht ein **neues** Ereignis in einem Spiel, in dem der Erfolg noch offen ist; eine alte Subvention oder ein alter Rang aus einem Spielstand zählt nicht noch einmal (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Dein Rang, Subventionen und der Ruf werden in [Unternehmensrang, Vorteile und Hauptquartier](company.html), [Subventionen](subsidies.html) und [Ruf der Städte](reputation.html) erklärt.

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 17 Erfolge und 9 Zähler stehen im Skript. Es präzisiert die offiziellen Texte: Hausmeister bedeutet, dass die Lieferbewertung Ausgezeichnet erreicht, Ich war es nicht einen Ruf unter 1 %, Zwischenstopp am Gipfel den ersten Wagen über 500 m, Perfektionist Abreissen-Neubauen-Abreissen-Neubauen derselben Station und Museumsflotte alle Schiffsmodelle des Grundspiels gleichzeitig auf Linien. Nur Fahrzeuge, Fracht und Tiere des Grundspiels zählen für die Zähler.
result: refines
```
