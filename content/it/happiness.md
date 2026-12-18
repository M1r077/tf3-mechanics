---
title: Felicità e comfort dei passeggeri
summary: Come si calcola la valutazione Felicità della cittadina dai viaggiatori insoddisfatti, cosa aggiunge al comfort ogni edificio di stazione e da dove viene il comfort dei veicoli.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | di comfort dell'Edificio principale grande
fact: ×2 | di peso per i viaggi dentro la cittadina
fact: 70 % | di viaggiatori insoddisfatti danno 0 a Normale
---

La Felicità è una delle sei valutazioni della cittadina. Gli script prendono la quota di **viaggiatori insoddisfatti** della cittadina e la trasformano in una valutazione. Se un singolo viaggiatore è insoddisfatto (attesa, tempo di viaggio, comfort) lo decide il motore del gioco, non gli script.

## La valutazione Felicità

- Il gioco conta i viaggiatori della cittadina e quanti di loro sono insoddisfatti: i viaggi **dentro** la cittadina contano **due volte**, i viaggi verso e dalla cittadina una volta, residenti e visitatori allo stesso modo (`town_util.tl:420-431`).
- Sotto i 15 viaggiatori il gioco ne conta 15, così una cittadina piccola con pochi insoddisfatti non viene rovinata subito (`town_util.tl:432-435`).
- La quota di viaggiatori insoddisfatti viene poi posta tra due limiti fissati dall'impostazione **Sensibilità felicità**: al limite inferiore o sotto la valutazione è piena, al limite superiore o sopra è 0, e in mezzo scende in modo regolare (`town_util.tl:436-443`).

| Sensibilità | Livello predefinito | Valutazione piena fino a | Valutazione 0 da | Fonte |
|---|---|---|---|---|
| No | - | sempre piena | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % insoddisfatti | 84 % insoddisfatti | `difficulty_util.tl:46` |
| ×0,75 | Facile | 2,5 % insoddisfatti | 77 % insoddisfatti | `difficulty_util.tl:112` |
| ×1 | Normale | 0 % insoddisfatti | 70 % insoddisfatti | `difficulty_util.tl:140` |
| ×1,5 | Difficile | 0 % insoddisfatti | 59 % insoddisfatti | `difficulty_util.tl:167` |
| ×2 | Molto difficile | 0 % insoddisfatti | 49 % insoddisfatti | `difficulty_util.tl:194` |
| ×3 | - | 0 % insoddisfatti | 34 % insoddisfatti | `difficulty_util.tl:46` |

- Esempio a Normale: il 35 % di viaggiatori insoddisfatti dà una Felicità del 50 %.
- Come per le altre valutazioni, la più bassa delle sei fissa la crescita della cittadina (vedi [Crescita delle cittadine](towns.html)).

## Comfort delle stazioni

```diagram station_comfort
```

- Il comfort di una stazione è **1 + la somma del comfort dei suoi edifici** (`modulesutil.lua:22-31`). Stazioni ferroviarie, stazioni di autobus e tram, porti, aeroporti e aerodromi usano tutti questa regola (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Gli edifici si sommano: un Edificio principale grande e un Edificio ausiliario grande danno +45 %.
- Il menu di costruzione lo mostra come "Comfort: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Edificio | Comfort | Fonte |
|---|---|---|
| Stazione ferroviaria, edificio principale: Edificio principale piccolo · medio · grande | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Stazione ferroviaria, edificio ausiliario: Edificio ausiliario piccolo · medio · grande | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Stazione di autobus e tram: Edificio passeggeri piccolo · grande | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Porto: Edificio piccolo · Edificio grande · Edificio principale grande | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- Le epoche B e C di ogni edificio hanno lo stesso valore dell'epoca A.
- Quanto il comfort della stazione mantiene soddisfatto un passeggero in attesa lo decide il motore. Le partite create prima di questa modifica di bilanciamento (note di versione 40459 e 40464) mantengono la vecchia forza ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); le partite più recenti usano un valore più forte che non è negli script (sconosciuto).

## Comfort dei veicoli

- Ogni modello di veicolo ha il proprio comfort. Un modello che non ne fissa uno riceve un valore predefinito: 0,5 per treni, autobus e tram, 0,2 per gli aerei, 0,7 per le navi (`base_mod.lua:46-61`).
- Su un treno, la barra **Comfort** usa il comfort più basso delle parti con posti a sedere; la locomotiva non lo abbassa (`vehicle_store_util.tl:311-314`).
- Un veicolo usurato perde comfort (vedi [Veicoli](vehicles.html)).
- Tre monumenti danno +25 % di comfort a un tipo di veicolo della loro cittadina: Museo navale (navi), Castello di Neuschwanstein (veicoli stradali), Teatro dell'opera (treni) (vedi [Monumenti](landmarks.html)).

## Buono a sapersi

- **Stazioni sovraffollate**: il gioco avvisa "La stazione è sovraffollata, i passeggeri andranno via." (`overcrowding.script.tl:26-29`).
- Il livello di soddisfazione dei passeggeri e la finestra dei residenti mostrano chi è insoddisfatto; gli script leggono solo i totali.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Valutazione dalla quota di viaggiatori insoddisfatti, viaggi dentro la cittadina contati due volte, almeno 15 contati; limiti fissati dalla Sensibilità felicità; comfort della stazione = 1 + la somma dei suoi edifici (da +5 % a +30 % ciascuno); perché un viaggiatore è insoddisfatto lo decide il motore.
result: refines
```
