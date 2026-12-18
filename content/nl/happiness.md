---
title: Blijdschap en comfort van reizigers
summary: Hoe de beoordeling Blijdschap van de stad wordt berekend uit ontevreden reizigers, wat elk stationsgebouw aan comfort toevoegt en waar het comfort van voertuigen vandaan komt.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | comfort van het Groot hoofdgebouw
fact: ×2 | gewicht van ritten binnen de stad
fact: 70 % | ontevreden reizigers geven 0 bij Gemiddeld
---

Blijdschap is een van de zes beoordelingen van de stad. De scripts nemen het aandeel **ontevreden reizigers** van de stad en maken daar een beoordeling van. Of één reiziger ontevreden is (wachten, reistijd, comfort) beslist de game-engine, niet de scripts.

## De beoordeling Blijdschap

- Het spel telt de reizigers van de stad en hoeveel ervan ontevreden zijn: ritten **binnen** de stad tellen **dubbel**, ritten naar en vanuit de stad één keer, inwoners en bezoekers gelijk (`town_util.tl:420-431`).
- Onder 15 reizigers telt het spel er 15, zodat een kleine stad met een paar ontevreden mensen niet meteen geruïneerd is (`town_util.tl:432-435`).
- Het aandeel ontevreden reizigers wordt dan tussen twee grenzen gezet die de instelling **Gevoeligheid blijdschap** bepaalt: op of onder de onderste grens is de beoordeling vol, op of boven de bovenste grens 0, en daartussen daalt ze gelijkmatig (`town_util.tl:436-443`).

| Gevoeligheid | Preset | Volle beoordeling tot | Beoordeling 0 vanaf | Bron |
|---|---|---|---|---|
| Uit | - | altijd vol | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % ontevreden | 84 % ontevreden | `difficulty_util.tl:46` |
| ×0,75 | Makkelijk | 2,5 % ontevreden | 77 % ontevreden | `difficulty_util.tl:112` |
| ×1 | Gemiddeld | 0 % ontevreden | 70 % ontevreden | `difficulty_util.tl:140` |
| ×1,5 | Moeilijk | 0 % ontevreden | 59 % ontevreden | `difficulty_util.tl:167` |
| ×2 | Heel moeilijk | 0 % ontevreden | 49 % ontevreden | `difficulty_util.tl:194` |
| ×3 | - | 0 % ontevreden | 34 % ontevreden | `difficulty_util.tl:46` |

- Voorbeeld bij Gemiddeld: 35 % ontevreden reizigers geven een Blijdschap van 50 %.
- Net als bij de andere beoordelingen bepaalt de laagste van de zes de groei van de stad (zie [Stadsgroei](towns.html)).

## Stationscomfort

```diagram station_comfort
```

- Het comfort van een station is **1 + de som van het comfort van zijn gebouwen** (`modulesutil.lua:22-31`). Treinstations, bus- en tramstations, havens, luchthavens en vliegvelden gebruiken allemaal deze regel (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- De gebouwen tellen op: een Groot hoofdgebouw en een Groot bijgebouw geven +45 %.
- Het bouwmenu toont het als "Comfort: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Gebouw | Comfort | Bron |
|---|---|---|
| Treinstation, hoofdgebouw: Klein · Middelgroot · Groot hoofdgebouw | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Treinstation, bijgebouw: Klein · Middelgroot · Groot bijgebouw | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Bus- en tramstation: Klein · Groot reizigersgebouw | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Haven: Klein gebouw · Groot gebouw · Groot hoofdgebouw | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- De tijdperken B en C van elk gebouw hebben dezelfde waarde als tijdperk A.
- Hoe sterk stationscomfort een wachtende reiziger tevreden houdt, bepaalt de engine. Spellen die vóór deze balanswijziging zijn gemaakt (release notes 40459 en 40464) houden de oude sterkte ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); nieuwere spellen gebruiken een sterkere waarde die niet in de scripts staat (onbekend).

## Voertuigcomfort

- Elk voertuigmodel heeft zijn eigen comfort. Een model dat er geen instelt, krijgt een standaardwaarde: 0,5 voor treinen, bussen en trams, 0,2 voor vliegtuigen, 0,7 voor schepen (`base_mod.lua:46-61`).
- Bij een trein gebruikt de balk **Comfort** het laagste comfort van de delen met zitplaatsen; de locomotief verlaagt het niet (`vehicle_store_util.tl:311-314`).
- Een versleten voertuig verliest comfort (zie [Voertuigen](vehicles.html)).
- Drie bezienswaardigheden geven +25 % comfort aan één soort voertuig van hun stad: Maritiem Museum (schepen), Slot Neuschwanstein (wegvoertuigen), Opera (treinen) (zie [Bezienswaardigheden](landmarks.html)).

## Goed om te weten

- **Overvolle stations**: het spel waarschuwt "Het station is overvol, waardoor er reizigers zullen weglopen." (`overcrowding.script.tl:26-29`).
- De laag reizigerstevredenheid en het inwonersvenster tonen wie ontevreden is; de scripts lezen alleen de totalen.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Beoordeling uit het aandeel ontevreden reizigers, ritten binnen de stad dubbel geteld, minstens 15 geteld; grenzen bepaald door de Gevoeligheid blijdschap; stationscomfort = 1 + de som van zijn gebouwen (elk +5 % tot +30 %); waarom één reiziger ontevreden is, beslist de engine.
result: refines
```
