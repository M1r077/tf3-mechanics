---
title: Bonheur et confort des passagers
summary: Comment la note Bonheur de la ville se calcule à partir des voyageurs mécontents, ce que chaque bâtiment de gare ajoute au confort, et d'où vient le confort des véhicules.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | de confort pour le Grand bâtiment principal
fact: ×2 | de poids pour les trajets à l'intérieur de la ville
fact: 70 % | de voyageurs mécontents donnent 0 en Normale
---

Le Bonheur est l'une des six notes de la ville. Les scripts prennent la part de **voyageurs mécontents** de la ville et en font une note. Le moteur du jeu décide si un voyageur est mécontent (attente, temps de trajet, confort), pas les scripts.

## La note Bonheur

- Le jeu compte les voyageurs de la ville et combien d'entre eux sont mécontents : les trajets **à l'intérieur** de la ville comptent **deux fois**, les trajets vers et depuis la ville une fois, habitants comme visiteurs (`town_util.tl:420-431`).
- Sous 15 voyageurs, le jeu en compte 15 : une petite ville avec quelques mécontents n'est pas ruinée d'un coup (`town_util.tl:432-435`).
- La part de voyageurs mécontents est ensuite placée entre deux limites fixées par le réglage **Sensibilité au bonheur** : à la limite basse ou en dessous, la note est pleine ; à la limite haute ou au-dessus, elle vaut 0 ; entre les deux, elle baisse de façon régulière (`town_util.tl:436-443`).

| Sensibilité | Préréglage | Note pleine jusqu'à | Note 0 dès | Source |
|---|---|---|---|---|
| Désactivé | - | toujours pleine | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % de mécontents | 84 % de mécontents | `difficulty_util.tl:46` |
| ×0,75 | Facile | 2,5 % de mécontents | 77 % de mécontents | `difficulty_util.tl:112` |
| ×1 | Normale | 0 % de mécontents | 70 % de mécontents | `difficulty_util.tl:140` |
| ×1,5 | Difficile | 0 % de mécontents | 59 % de mécontents | `difficulty_util.tl:167` |
| ×2 | Très difficile | 0 % de mécontents | 49 % de mécontents | `difficulty_util.tl:194` |
| ×3 | - | 0 % de mécontents | 34 % de mécontents | `difficulty_util.tl:46` |

- Exemple en Normale : 35 % de voyageurs mécontents donnent une note Bonheur de 50 %.
- Comme pour les autres notes, la plus basse des six fixe la croissance de la ville (voir [Croissance des villes](towns.html)).

## Confort des gares

```diagram station_comfort
```

- Le confort d'une gare vaut **1 + la somme du confort de ses bâtiments** (`modulesutil.lua:22-31`). Gares ferroviaires, gares de bus et de tram, ports, aéroports et aérodromes suivent tous cette règle (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Les bâtiments s'additionnent : un Grand bâtiment principal et un Grand bâtiment annexe donnent +45 %.
- Le menu de construction l'affiche comme « Confort : +x % » (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Bâtiment | Confort | Source |
|---|---|---|
| Gare ferroviaire, bâtiment principal : Petit bâtiment principal · Bâtiment principal moyen · Grand bâtiment principal | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Gare ferroviaire, bâtiment annexe : Petit bâtiment annexe · Bâtiment annexe de taille moyenne · Grand bâtiment annexe | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Gare de bus et de tram : Petit bâtiment pour passagers · Grand bâtiment pour passagers | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Port : Petit bâtiment · Grand bâtiment · Grand bâtiment principal | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- Les époques B et C de chaque bâtiment ont la même valeur que l'époque A.
- Le moteur décide à quel point le confort de la gare garde un passager en attente content. Les parties créées avant ce changement d'équilibrage (notes de version 40459 et 40464) gardent l'ancienne force ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`) ; les parties plus récentes utilisent une valeur plus forte qui n'est pas dans les scripts (inconnue).

## Confort des véhicules

- Chaque modèle de véhicule a son propre confort. Un modèle qui n'en fixe pas reçoit une valeur par défaut : 0,5 pour les trains, bus et trams, 0,2 pour les avions, 0,7 pour les navires (`base_mod.lua:46-61`).
- Sur un train, la barre **Confort** prend le confort le plus bas des parties avec des sièges ; la locomotive ne la baisse pas (`vehicle_store_util.tl:311-314`).
- Un véhicule usé perd du confort (voir [Véhicules](vehicles.html)).
- Trois monuments donnent +25 % de confort à un type de véhicule de leur ville : Bateau musée (navires), Château de Neuschwanstein (véhicules routiers), Opéra (trains) (voir [Monuments](landmarks.html)).

## Bon à savoir

- **Gares surchargées** : le jeu avertit « La gare est bondée. Des passagers vont partir. » (`overcrowding.script.tl:26-29`).
- Le calque de satisfaction des passagers et la fenêtre des habitants montrent qui est mécontent ; les scripts ne lisent que les totaux.

```check
official: « Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents. » ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Note tirée de la part des voyageurs mécontents, trajets à l'intérieur de la ville comptés deux fois, au moins 15 comptés ; limites fixées par la Sensibilité au bonheur ; confort de la gare = 1 + la somme de ses bâtiments (+5 % à +30 % chacun) ; le moteur décide pourquoi un voyageur est mécontent.
result: refines
```
