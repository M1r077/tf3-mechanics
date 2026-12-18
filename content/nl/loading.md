---
title: Laad- en lossnelheid
summary: Wat een voertuig snel of langzaam laat laden bij een halte: het voertuig, de perronsecties en de voorraad die de vracht afgeeft of ontvangt.
domain: stations
official: gamemanual:management:linesvehicles#loading_speed
status: verified
updated: 2026-12-17
game: 40464
fact: ×2 | gespecialiseerde perronsectie
fact: ×0,25 | verkeerde sectie of trein te lang
fact: ×4 | in het beste geval: gespecialiseerd perron en opslagplaats
---

De tijd die een voertuig bezig is met laden of lossen, is zijn eigen laadsnelheid vermenigvuldigd met twee factoren: een voor het **perron** en een voor de **voorraad** aan de andere kant (opslagplaats, industriebedrijf, stad).

```diagram loading_factors
```

## 1. Het voertuig

Elk voertuig heeft een basislaadsnelheid, te zien in de showroom en in het voertuigvenster ("2.0x"). Alles hieronder vermenigvuldigt die.

## 2. De perronfactor

Voor het spel is een perron geen rij modules, maar een **lijst van secties, één per vrachtklasse**, waarbij de lengtes van alle modules van die klasse worden opgeteld.

```diagram loading_sections
```

| Wagons… | Factor | Bron |
|---|---|---|
| op een sectie van hun klasse (bulkwagons, bulksectie) | **×2** | `modular_station.script.lua:1042` |
| op een universele sectie | ×1 | `modular_station.script.lua:1042` |
| zonder sectie van hun klasse aan het perron | **×0,25** (constante van de laadtooltip; de factor zelf past de engine toe) | `cargo_react_util.tl:61` |
| voorbij de perronlengte (trein te lang) | **×0,25** (constante van de laadtooltip; de factor zelf past de engine toe) | `cargo_react_util.tl:62` |

- De factor is een **mix naar aandeel van de trein**: als 3/4 van de wagons past en 1/4 niet, is de factor ¾ × 2 + ¼ × 0,25 ≈ ×1,56 (`cargo_react_util.tl:64-71`, dezelfde verdeling die het spel toont als "Gedeeltelijk gespecialiseerde terminal").
- **Waar** de wagons aan het perron staan, maakt niet uit, alleen de opgetelde lengtes tellen (gemeten in het spel).
- Weg: gespecialiseerde vrachtwagenterminals geven ×2 (`modular_terminal.script.lua:2957`); de kleine haltes langs de straat zijn altijd ×1 (`small_stops.script.lua:19`).
- Reizigersperrons zijn ×1.

## 3. De voorraadfactor

Bij het lossen gaat elke eenheid naar een ontvanger: een opslagmodule, een industriebedrijf of een stadsgebouw. De voorraad van de ontvanger heeft zijn eigen factor.

| Ontvanger | Factor | Bron |
|---|---|---|
| **gespecialiseerde** opslagmodule (vloeistof, bulk, dieplader, goederen) | **×2** | `modules.script.lua:120`, `warehouse.script.lua:300-318` |
| **universele** opslagplaats | ×1 | `warehouse.script.lua:274-288` |
| industriebedrijf | ×1 | gemeten in het spel |

- Elke opslagmodule vraagt om ×2, maar universele modules voegen alleen capaciteit toe aan **één gedeelde universele voorraad**, die met ×1 wordt aangemaakt. Alleen gespecialiseerde modules krijgen een eigen voorraad met ×2.
- De tooltip van het spel noemt deze factor "Gespecialiseerde opslagplaats: +100 %" (`cargo_react_util.tl:52-55`).
- Tijdens één losbeurt bedient het spel de ontvangers **om de beurt**, dus de snelheid verandert tijdens het lossen als een deel van de vracht naar een opslagplaats gaat en een deel naar een industriebedrijf (gemeten in het spel).

```engine
Welke ontvanger elke eenheid krijgt, en de uiteindelijke vermenigvuldiging, gebeuren in de engine. De factoren hierboven zijn de invoer die de scripts eraan geven; het resultaat is gecontroleerd met de waarden die de engine beschikbaar stelt (meting met [Platform Details](https://mod.io/g/transportfever3/m/platform-details), oktober 2026).
```

## Wat het spel toont

- De laadindicator wordt boven ×1,5 als **versneld** en onder ×0,75 als **vertraagd** weergegeven (`cargo_react_util.tl:120-123`).
- Beweeg de muis erover: de tooltip toont "Gespecialiseerde terminal", "Specialisaties komen niet overeen", "Terminal te kort" en "Gespecialiseerde opslagplaats", elk met een percentage (`cargo_react_util.tl:77-100`).

## Voorbeeld

Een trein van 8 bulkwagons, 160 m lang, lost steenkool.

| Station | Perron | Ontvanger | Factor |
|---|---|---|---|
| universeel perron 160 m | ×1 | staalbedrijf | **×1** |
| bulkperron 160 m | ×2 | staalbedrijf | **×2** |
| bulkperron 160 m | ×2 | gespecialiseerde bulkopslag | **×4** |
| bulkperron 160 m | ×2 | universele opslagplaats | **×2** |
| universeel perron 120 m (trein 40 m te lang) | ¾ × 1 + ¼ × 0,25 ≈ ×0,81 | staalbedrijf | **×0,81** |

## Waar de vracht gelost wordt

Elke halte van een lijn heeft een lijst **Lading**, in het venster "Vrachtfilter" van de halte. Bij de halte houdt het voertuig de vracht uit die lijst aan boord; de rest wordt gelost in elke voorraad in het verzorgingsgebied die hem aanneemt, ook in een opslagplaats (gemeten in het spel).

- Zo leegt een trein zich halverwege zijn lijn in een opslagplaats. In het spel: bij een halte naast een opslagplaats, met alleen plastic in de lijst, gingen de gereedschappen aan boord naar de opslagplaats, ook al was die bijna vol.
- Een passagiersperron heeft geen vrachtoverslag: daar blijft de vracht aan boord (gemeten in het spel).
- Wil je de vracht aan boord houden, voeg hem dan toe aan de lijst Lading van die halte.

```tip
**Verdwijnt vracht bij een halte naast een opslag? Zet die in de lijst Lading van die halte.** Alles wat niet in de lijst staat, wordt gelost in een voorraad binnen bereik, en de opslag betaalt er niets voor.
```

| Optie in "Vrachtfilter" | Wat het doet | Bron |
|---|---|---|
| "Alle vracht bij aankomst verplicht lossen" | tooltip: "Vracht lossen, ook als de voorraden vol zijn"; de vracht die niet past, wordt vernietigd: het spel geeft het station als bestemming, en een station verbruikt nooit vracht (gemeten in het spel). Uit bij een nieuwe halte. | `cargofilter_window.tl:820`, `line_util.tl:489` |
| "Vracht bij aankomst vernietigen na wijziging configuratie" | lost of vernietigt de vracht aan boord als er bij deze halte vracht wacht voor een andere laadconfiguratie van het voertuig; welke van de twee bepaalt de engine | `cargofilter_window.tl:830` |
| "Vervangen door nieuwere vracht indien beschikbaar" | vernietigt vracht die terug is bij de halte waar hij geladen werd, als er nieuwere vracht van hetzelfde type wacht | `cargofilter_window.tl:841` |

## Meerdere soorten vracht op één lijn

- De lijst **Lading** van een halte is een ja/nee per vrachttype, **zonder volgorde**: de speler kan niet instellen welke vracht als eerste geladen wordt. De pictogrammen worden gewoon in de vrachtvolgorde van het spel getekend (`line_util.tl:484-488`, `line_util.tl:519`, `cargofilter_window.tl:634-646`).
- Een wagon of vrachtwagen die meerdere soorten vracht aanneemt, heeft per compartiment meerdere **laadconfiguraties**; de capaciteit van het compartiment is de grootste daarvan, niet hun som (`model_metadata_util.lua:682-733`, `vehicle_metadata_util.lua:27-37`). Hij vervoert er dus één tegelijk.
- Bij nieuwe voertuigen staat de automatische keuze van de configuratie aan voor elk compartiment (`vehicle_react_util.tl:340`), en het spel heeft geen venster om de vracht van een voertuig met de hand te kiezen.
- Passagiers en vracht kunnen een lijn delen: de scripts weigeren nooit vracht bij een halte omdat die ook passagiers aanneemt (`line_util.tl:1639-1644`). Vracht wordt alleen geschrapt bij een halte waarvan de terminal geen vracht kan laden of lossen (`line_util.tl:633-659`).
- Met meerdere soorten vracht gedragen **Volledige belading (willekeurig)** en **Volledige belading (alle)** zich verschillend: zie [Vertrekinstellingen: volledige belading, Vulniveau en stoptijden](departure.html).
- Past de configuratie niet, dan toont het spel een melding **Line Issue**, bijvoorbeeld "No Vehicle on the Line Can Transport Cargo Type "{cargoType}"" (geen voertuig op de lijn kan deze vracht vervoeren) (`line_issue.script.tl:60-69`, `line_issue.script.tl:166-172`).

```engine
In welke volgorde meerdere soorten vracht geladen worden, hoe een gedeelde voorraad over wachtende voertuigen verdeeld wordt en hoe een voertuig zijn laadconfiguratie kiest, wordt door de engine bepaald.
```

## De automatische configuratie

Zolang niemand een wijziging heeft opgeslagen in het venster "Vrachtfilter" van een halte, wat haar op die lijn voorgoed uitschakelt (`line_util.tl:956-959`, `cargofilter_window.tl:530`), vult het spel de lijsten Lading zelf telkens als de lijn wordt aangemaakt, een halte wordt toegevoegd of verwijderd, de haltes worden herschikt of een waypoint wordt toegevoegd (`manager_window.tl:6960`, `:6786`, `:6845`, `:6879`, `:6963`). Een halte naar een ander station of perron verplaatsen, en een waypoint verwijderen of verplaatsen, start haar niet (`manager_window.tl:7099-7116`, `manager_window.tl:7216-7240`).

- Ze begint opnieuw met lege lijsten. Passagiers blijven alleen als minstens 2 haltes passagiers nemen en de lijn echt mensen verbindt: een halte met een verzorgingsgebied, of woningen aan de ene en werkplekken aan de andere kant (`line_util.tl:700-751`, `line_util.tl:965-969`).
- Producenten en afnemers zijn industrieën en stadsgebouwen. Een opslagplaats doet alleen mee waar er een ontbreekt: ze is de **bron** van een vracht die een afnemer op de lijn nodig heeft maar die niets op de lijn maakt, en de **bestemming** van een vracht die op de lijn wordt gemaakt maar die niets op de lijn verbruikt (`line_util.tl:753-786`). Heeft een gespecialiseerde module te weinig vrije plaatsen voor beide, dan valt eerst de boostervracht weg, dan de bestemming (`line_util.tl:842-865`).
- Een halte laadt een vracht als een andere halte van de lijn ze neemt, en de vracht blijft op de laadlijst van de volgende haltes tot de eerste halte die ze neemt, dus ze wordt onderweg niet gelost (`line_util.tl:893-911`, `line_util.tl:926-954`). Een opslagplaats onderweg vangt dus geen vracht meer op die voor een industrie verderop bedoeld is. Past er niets, dan laadt elke halte wat ze maakt (`line_util.tl:913-924`).
- Zodra een filter met de hand is gewijzigd, is de lijn gemarkeerd als aangepast (`cargofilter_window.tl:530`) en raakt de automatische configuratie haar nooit meer aan, ook niet als er later haltes bijkomen (`line_util.tl:957`).

```engine
De scripts schrijven alleen de lijsten Lading; het lossen zelf doet de engine. De regel hierboven (wat niet op de lijst staat, wordt gelost in elke voorraad die het aanneemt) is in het spel waargenomen met [Platform Details](https://mod.io/g/transportfever3/m/platform-details), november 2026.
```

## Goed om te weten

- Stations binnen een industriebedrijf zijn altijd gespecialiseerd in de vracht die dat bedrijf nodig heeft (officiële wiki).
- Gespecialiseerde opslagmodules bevriezen ook de bezorgtimer van de vracht die ze opslaan (officiële wiki); een universele opslagplaats doet dat niet.
- [Platform Details](https://mod.io/g/transportfever3/m/platform-details) toont beide factoren voor elk voertuig aan een perron, en waar de geloste vracht naartoe ging.

```check
official: "Loading speed is also influenced by the vehicle's specialization, the terminal's specialization and where applicable, a warehouse's specialization." Gespecialiseerde opslagplaatsen "enable faster loading / unloading speeds". ([Lines and Vehicles](https://wiki.transportfever3.com/doku.php?id=gamemanual:management:linesvehicles), [Warehouses](https://wiki.transportfever3.com/doku.php?id=gamemanual:infrastructure:warehouses))
scripts: Gespecialiseerde sectie ×2, universeel ×1, geen passende sectie ×0,25, voorbij het perron ×0,25, gemengd naar aandeel van de trein; gespecialiseerde opslagmodule ×2, universele opslagplaats ×1.
result: refines
```
