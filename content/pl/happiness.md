---
title: Zadowolenie i wygoda pasażerów
summary: Jak ocena Zadowolenie miasta jest liczona z niezadowolonych podróżnych, co każdy budynek stacji dodaje do wygody i skąd bierze się wygoda pojazdów.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | wygody z budynku Duży budynek główny
fact: ×2 | waga podróży wewnątrz miasta
fact: 70 % | niezadowolonych podróżnych daje 0 przy poziomie „Normalny”
---

Zadowolenie to jedna z sześciu ocen miasta. Skrypty biorą udział **niezadowolonych podróżnych** miasta i zamieniają go w ocenę. To, czy pojedynczy podróżny jest niezadowolony (czekanie, czas podróży, wygoda), rozstrzyga silnik gry, nie skrypty.

## Ocena Zadowolenie

- Gra liczy podróżnych miasta i ilu z nich jest niezadowolonych: podróże **wewnątrz** miasta liczą się **podwójnie**, podróże do miasta i z miasta raz, zarówno mieszkańcy, jak i goście (`town_util.tl:420-431`).
- Poniżej 15 podróżnych gra liczy 15, więc małe miasto z kilkoma niezadowolonymi nie jest od razu zrujnowane (`town_util.tl:432-435`).
- Udział niezadowolonych podróżnych jest potem umieszczany między dwoma progami ustalonymi przez ustawienie **Wrażliwość na zadowolenie**: na dolnym progu lub poniżej ocena jest pełna, na górnym progu lub powyżej wynosi 0, a pomiędzy spada równomiernie (`town_util.tl:436-443`).

| Wrażliwość | Gotowy poziom | Pełna ocena do | Ocena 0 od | Źródło |
|---|---|---|---|---|
| „Wył.” | - | zawsze pełna | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % niezadowolonych | 84 % niezadowolonych | `difficulty_util.tl:46` |
| ×0,75 | „Niski” | 2,5 % niezadowolonych | 77 % niezadowolonych | `difficulty_util.tl:112` |
| ×1 | „Normalny” | 0 % niezadowolonych | 70 % niezadowolonych | `difficulty_util.tl:140` |
| ×1,5 | „Wysoki” | 0 % niezadowolonych | 59 % niezadowolonych | `difficulty_util.tl:167` |
| ×2 | „Bardzo wysoki” | 0 % niezadowolonych | 49 % niezadowolonych | `difficulty_util.tl:194` |
| ×3 | - | 0 % niezadowolonych | 34 % niezadowolonych | `difficulty_util.tl:46` |

- Przykład przy poziomie „Normalny”: 35 % niezadowolonych podróżnych daje Zadowolenie 50 %.
- Jak przy innych ocenach, najniższa z sześciu wyznacza rozwój miasta (patrz [Rozwój miast](towns.html)).

## Wygoda stacji

```diagram station_comfort
```

- Wygoda stacji to **1 + suma wygody jej budynków** (`modulesutil.lua:22-31`). Dworce kolejowe, przystanki autobusowe i tramwajowe, porty, lotniska i lądowiska stosują tę samą zasadę (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Budynki się sumują: Duży budynek główny i Duży budynek boczny dają +45 %.
- Menu budowy pokazuje to jako „Wygoda: +x %” (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Budynek | Wygoda | Źródło |
|---|---|---|
| Dworzec kolejowy, budynek główny: Mały · Średni · Duży budynek główny | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Dworzec kolejowy, budynek boczny: Mały · Średni · Duży budynek boczny | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Przystanek autobusowy i tramwajowy: Mała · Duża poczekalnia | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Port: Mały budynek · Duży budynek · Duży budynek główny | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- Epoki B i C każdego budynku mają tę samą wartość co epoka A.
- Jak mocno wygoda stacji utrzymuje zadowolenie czekającego pasażera, ustala silnik. Gry utworzone przed tą zmianą balansu (informacje o wersji 40459 i 40464) zachowują dawną siłę ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); nowsze gry używają silniejszej wartości, której nie ma w skryptach (nieznana).

## Wygoda pojazdów

- Każdy model pojazdu ma własną wygodę. Model, który jej nie ustala, dostaje wartość domyślną: 0,5 dla pociągów, autobusów i tramwajów, 0,2 dla samolotów, 0,7 dla statków (`base_mod.lua:46-61`).
- W pociągu pasek **Wygoda** bierze najniższą wygodę części z miejscami siedzącymi; lokomotywa jej nie obniża (`vehicle_store_util.tl:311-314`).
- Zużyty pojazd traci wygodę (patrz [Pojazdy](vehicles.html)).
- Trzy zabytki dają +25 % wygody jednemu rodzajowi pojazdów swojego miasta: Muzeum Morskie (statki), Zamek Neuschwanstein (pojazdy drogowe), Opera Miejska (pociągi) (patrz [Zabytki](landmarks.html)).

## Warto wiedzieć

- **Przepełnione stacje**: gra ostrzega „Dworzec jest przepełniony, pasażerowie zaczną odchodzić.” (`overcrowding.script.tl:26-29`).
- Warstwa zadowolenia pasażerów i okno mieszkańca pokazują, kto jest niezadowolony; skrypty czytają tylko sumy.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Ocena z udziału niezadowolonych podróżnych, podróże wewnątrz miasta liczone podwójnie, liczonych co najmniej 15; progi ustala Wrażliwość na zadowolenie; wygoda stacji = 1 + suma jej budynków (każdy od +5 % do +30 %); dlaczego podróżny jest niezadowolony, rozstrzyga silnik.
result: refines
```
