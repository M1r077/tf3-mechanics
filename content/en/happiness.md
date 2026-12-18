---
title: Passenger happiness and comfort
summary: How the town's Happiness rating is computed from unhappy travellers, what each station building adds to comfort, and where vehicle comfort comes from.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | comfort of the Large Passenger Main Building
fact: ×2 | weight of trips inside the town
fact: 70 % | unhappy travellers that give 0 at Normal
---

Happiness is one of the six town ratings. The scripts take the share of **unhappy travellers** of the town and turn it into a rating. Whether a single traveller is unhappy (waiting, travel time, comfort) is decided by the game engine, not by the scripts.

## The Happiness rating

- The game counts the travellers of the town and how many of them are unhappy: trips **inside** the town count **twice**, trips to and from the town once, residents and visitors alike (`town_util.tl:420-431`).
- Below 15 travellers the game counts 15, so a small town with a few unhappy people is not ruined at once (`town_util.tl:432-435`).
- The share of unhappy travellers is then placed between two limits set by the **Happiness sensitivity** setting: at or below the lower limit the rating is full, at or above the upper limit it is 0, and in between it falls evenly (`town_util.tl:436-443`).

| Sensitivity | Preset | Full rating up to | Rating 0 from | Source |
|---|---|---|---|---|
| Off | – | always full | – | `town_util.tl:421-423` |
| ×0.5 | – | 20 % unhappy | 84 % unhappy | `difficulty_util.tl:46` |
| ×0.75 | Easy | 2.5 % unhappy | 77 % unhappy | `difficulty_util.tl:112` |
| ×1 | Normal | 0 % unhappy | 70 % unhappy | `difficulty_util.tl:140` |
| ×1.5 | Hard | 0 % unhappy | 59 % unhappy | `difficulty_util.tl:167` |
| ×2 | Very Hard | 0 % unhappy | 49 % unhappy | `difficulty_util.tl:194` |
| ×3 | – | 0 % unhappy | 34 % unhappy | `difficulty_util.tl:46` |

- Example at Normal: 35 % unhappy travellers give a Happiness rating of 50 %.
- Like the other ratings, the lowest of the six sets the town's growth (see [Town growth](towns.html)).

## Station comfort

```diagram station_comfort
```

- A station's comfort is **1 + the sum of the comfort of its buildings** (`modulesutil.lua:22-31`). Train stations, bus and tram stations, harbours, airports and airfields all use this rule (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- The buildings add up: a Large Passenger Main Building and a Large Passenger Side Building give +45 %.
- The construction menu shows it as "Comfort: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Building | Comfort | Source |
|---|---|---|
| Train station, main building: small · medium · large | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Train station, side building: small · medium · large | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Bus and tram station: Small · Large Passenger Building | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Harbour: Small Building · Large Building · Large Main Building | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- The eras B and C of each building have the same value as era A.
- How much station comfort keeps a waiting passenger happy is set by the engine. Games created before this balancing change (release notes 40459 and 40464) keep the old strength ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); newer games use a stronger value that is not in the scripts (unknown).

## Vehicle comfort

- Each vehicle model has its own comfort. A model that sets none gets a default: 0.5 for trains, buses and trams, 0.2 for aircraft, 0.7 for ships (`base_mod.lua:46-61`).
- On a train, the **Comfort** bar uses the lowest comfort of the parts with seats; the locomotive does not lower it (`vehicle_store_util.tl:311-314`).
- A worn vehicle loses comfort (see [Vehicles](vehicles.html)).
- Three landmarks give +25 % comfort to one kind of vehicle of their town: Ship Museum (ships), Castle Neuschwanstein (road vehicles), Opera House (trains) (see [Landmarks](landmarks.html)).

## Good to know

- **Overcrowded stations**: the game warns "Station is overcrowded, passengers will be leaving." (`overcrowding.script.tl:26-29`).
- The passenger satisfaction layer and the resident window show who is unhappy; the scripts only read the totals.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Rating from the share of unhappy travellers, trips inside the town counted twice, at least 15 counted; limits set by the Happiness sensitivity; station comfort = 1 + sum of its buildings (+5 % to +30 % each); why one traveller is unhappy is decided by the engine.
result: refines
```
