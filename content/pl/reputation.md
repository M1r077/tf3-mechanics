---
title: Reputacja miast
summary: Co obniża ocenę Reputacja miasta, jak szybko wraca, co naprawdę dają uroczystości i kampanie reklamowe oraz dlaczego przerwana droga między dwoma miastami tak dużo kosztuje.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-17
game: 40464
fact: −33 % | za każde przerwane połączenie główne z innym miastem
fact: ≈ 67 % | odzysku na rok przy tempie kalendarza ×1 (≈ 200 % w czasie kampanii reklamowej); okno miasta pokazuje 33 % i 100 %
fact: 0,25 % | za każde usunięte dorosłe drzewo przy mieście
fact: 20 mln m³ | prac ziemnych kosztuje całą reputację
---

**Reputacja** to jedna z sześciu ocen w oknie miasta, a Władze miejskie biorą **najniższą** z nich (zobacz [Rozwój miast](towns.html)). Zaczyna się od 100 % i spada tylko przez to, co **ty** budujesz lub zawalasz: prace ziemne, usunięte drzewa i skały, wyburzone budynki miasta, nieuzyskane subsydia i przerwane połączenia główne. Czas, uroczystości i kampanie reklamowe ją przywracają.

```diagram rep_recovery
```

## Co ją obniża

Każda budowa, którą zatwierdzasz, jest sprawdzana przed wykonaniem; koszt trafia do danego miasta (`towns.script.tl:347-376`, `town_util.tl:980-998`). Liczą się tylko twoje budowy, a w edytorze map nic się nie liczy (`town_util.tl:996-998`, `towns.script.tl:298`, `towns.script.tl:347`).

| Powód w oknie miasta | Co kosztuje reputację | Źródło |
|---|---|---|
| **Usunięte drzewa** | 0,25 % za drzewo, × współczynnik odległości od najbliższego miasta, × wielkość drzewa (małe drzewa liczą się mniej) | `town_util.tl:1062-1068`, `town_authority_config.res.lua:5`, `model_metadata_util.lua:655-680` |
| **Usunięte skały** | 0,25 % za skałę, × współczynnik odległości | `town_util.tl:1066-1067`, `town_util.tl:802-803` |
| **Kształtowanie terenu** | 0,000005 % za m³ terenu podniesionego **lub** obniżonego: 20 milionów m³ = 100 %. Liczy się też teren kształtowany przez tory, drogi i budynki (zmniejszany od 10 000 m², do połowy od 50 000 m²) po 0,000025 % za m³ (4 miliony m³ = 100 %) oraz netto objętość nowych tuneli | `town_authority_config.res.lua:7-10`, `town_util.tl:1163-1187`, `town_util.tl:1321-1354` |
| **Wyburzone budynki** | 100 % za 40,5 % usuniętej pojemności dzielnicy (mieszkania, sklepy lub miejsca pracy tego miasta) | `town_authority_config.res.lua:6`, `town_util.tl:1083-1102` |
| **Nieuzyskane subsydia** | Zaopatrz miasto: jedna losowo wybrana kara, utrata reputacji (od 10 % do 60–90 % wg ryzyka) albo kara pieniężna; zawsze utrata reputacji, gdy kara pieniężna nie jest oferowana. Połącz miasta: 10–100 % × współczynnik odległości, w **obu** miastach (zobacz [Subsydia](subsidies.html)) | `deliver_cargo_town.script.tl:208-216`, `deliver_cargo_town.script.tl:215-217`, `deliver_cargo_town.script.tl:231`, `deliver_passengers.script.tl:120-121`, `towns.script.tl:426-427` |
| **Przerwane połączenia główne** | **1/3** za każde inne miasto, którego połączenie główne jest przerwane lub za długie | `town_util.tl:310-328`, `town_util.tl:1526` |

- Każdy powód ma limit 100 % (`town_util.tl:1529-1538`).
- Podczas budowy podpowiedź pokazuje **Reputacja: –x %**, z liczbą dotkniętych miast, jeśli jest ich kilka (`proposal_strings.script.tl:10-51`). Liczy koszt od pełnej oceny.
- Sadzenie drzew lub stawianie skał znosi tylko **Usunięte drzewa** lub **Usunięte skały**, po tych samych 0,25 % za sztukę. Nie pomaga przy innych powodach ani przy pełnej reputacji (`town_util.tl:1146-1156`, `town_util.tl:1548-1559`).
- Ustawienie Reputacja nowej gry to **Wył.** lub **Wł.** (Wł. w każdym ustawieniu wstępnym). Wył. oznacza zawsze pełną ocenę (`difficulty_util.tl:44`, `difficulty_util.tl:110`, `town_util.tl:330-333`).
- **Od 40464** miasto z wyłączonym rozwojem (piaskownica **Włącz rozwój miast** albo misja) ignoruje te zdarzenia: jego reputacja ani nie spada, ani nie rośnie. Ocena Bardzo złe nie wyłącza rozwoju (`towns.script.tl:359`, `towns.script.tl:416`, `town_eow.script.tl:1037-1038`, `town_development.tl:7-8`).

```engine
Jak szybko spada współczynnik odległości między miastem a usuniętym drzewem, jaką objętość terenu dostaje każde miasto, które drzewa tor lub droga usuwa automatycznie i które drogi liczą się jako połączenie główne miasta (oraz kiedy podróż jest „za długa”) to wartości silnika (getImpactFromDistance, getTerrainBrushVolumeImpact, getTerrainAlignmentImpact, getAutoRemovalEntityImpact, getTownProblems).
```

## Przerwane połączenia główne

Połączenie główne liczy się jako przerwane, gdy gra zgłasza **Połączenie drogowe między miastami zostało przerwane** lub **Czas podróży między miastami jest zbyt długi** (`town_util.tl:312-314`, `town_warning.script.tl:7-22`). Każde inne takie miasto kosztuje 1/3, a ocena pokazuje to **od razu** (`town_util.tl:335-337`):

| Przerwane połączenia | Reputacja najwyżej | Ocena | Źródło |
|---|---|---|---|
| 1 | 67 % | Bardzo dobre | `town_util.tl:901-903` |
| 2 | 33 % | Kiepskie | `town_util.tl:901-903` |
| 3 | 0 % | Bardzo złe: miasto przestaje rosnąć | `town_util.tl:548-574` |

- Dopóki przerwa trwa, kara jest też zapisywana w zapisanym wyniku, krok po kroku, przez 3 miesiące (`towns.script.tl:208-216`). Po naprawie drogi ta zapisana część wraca tylko w normalnym tempie odzysku: długa przerwa jeszcze przez jakiś czas kosztuje reputację.
- 67 % leży dokładnie na granicy Bardzo dobre: każda inna drobna strata obniża miasto do Dobre.

```tip scripts
**Zbuduj nową drogę, zanim usuniesz starą.** Każde przerwane połączenie główne od razu kosztuje jedną trzecią reputacji, a im dłużej trwa, tym dłużej trwa powrót.
```

## Jak wraca

- **Sama**: jeden poziom (1/6) co 3 miesiące czasu gry (360 s), co miesiąc (120 s) w czasie kampanii reklamowej (`towns.script.tl:192-206`). Przy tempie kalendarza ×1 to około **67 %** na rok, **200 %** z kampanią: od 0 % do pełna w około 1,5 roku. Okno miasta pokazuje **Roczny odzysk** 33 % i 100 %: stałe teksty, połowa rzeczywistego tempa (`town_react_util.tl:1067`). Zmierzone w mieście testowym: jeden poziom co 358 s, co 120 s z kampanią.
- Odzysk rozkłada zysk na wszystkie powody; nigdy nie przekracza wciąż otwartych przerwanych połączeń (`town_util.tl:1567-1605`).
- **Uroczystości** dodają **+50 %** za pierwszego pasażera, który w mieście wsiada do jednej z twoich linii, +50 % za pierwszy ładunek dostarczony do miasta, +50 % przy każdym awansie miasta na wyższy poziom i +20 % dla najbliższego miasta za pierwszy ładunek dostarczony do każdego przemysłu (`celebrations.script.tl:181-273`). Komunikat kończy się wtedy na **Reputacja w osiedlu wzrosła.** lub **Wzrost reputacji (…).** (`celebration_react_util.tl:63-75`). Liczą się tylko, gdy reputacja jest poniżej tego, na co pozwalają jeszcze przerwane połączenia główne (pełna minus 1/3 za każde przerwane połączenie), a ustawienie Reputacja jest na „Wł.”, i nie w misjach kampanii (`celebrations.script.tl:79-93`, `celebrations.script.tl:140-142`).
- **Zaopatrz miasto** daje przy przyjęciu albo zaliczkę w gotówce, albo od +5 % do +20 % × współczynnik ryzyka, losowo (`deliver_cargo_town.script.tl:203-206`, `deliver_cargo_town.script.tl:226-228`). Jak każdy zysk usuwa tylko istniejące straty (`towns.script.tl:418-424`).

## Kampania reklamowa

| Co | Wartość | Źródło |
|---|---|---|
| Cena | 10 M × współczynnik roku: 4 M w 1900 do 25 M w 2020, zaokrąglone do 1 M | `marketing_campaign_tool.script.tl:9-14` |
| Wymaga | jednego pozwolenia z zalet firmy | `marketing_campaign_tool.script.tl:83-95`, `company.script.tl:417-424` |
| Czas trwania | jeden rok | `marketing_campaign_tool.script.tl:136` |
| Reputacja | odzysk ×3 (≈ 200 % na rok, okno pokazuje 100 %); **żadnego** natychmiastowego zysku | `towns.script.tl:197`, `town_util.tl:834-843` |
| Mieszkańcy | twoje linie w tym mieście liczą się jako o połowę tańsze, gdy mieszkańcy wybierają, jak podróżować | `marketing_campaign_tool.script.tl:137`, `towns.script.tl:500-522` |

```engine
Skrypt liczy 360 sekund czasu gry na poziom (120 z kampanią), z miesiącem z 30 dni po 4 sekundy. Odzysk biegnie w czasie gry: przy wolniejszym kalendarzu rok kalendarza trwa dłużej, więc na pokazany rok wraca więcej. Jak mocno o połowę niższy koszt linii przyciąga mieszkańców do twoich linii, decyduje wybór trasy w silniku.
```

## Warto wiedzieć

- Patrz na podpowiedź przy budowie: jeśli pokazuje **Reputacja: –x %**, tunel lub łagodniejsza trasa często kosztuje mniej niż reputacja.
- Nigdy nie zostawiaj przerwanej głównej drogi między dwoma miastami: każda to od razu −33 %, a trzy przerwy zatrzymują miasto.
- Kampania reklamowa przy pełnej reputacji pomaga tylko twoim liniom, nie ocenie. Uruchom ją zaraz po dużych pracach, gdy odzysk ma co odrabiać.
- Premia **Odzyskiwanie reputacji** dużego modułu centrali (+1 %) widnieje w zakładce Premie, ale w skryptach zmienia tylko wartość, której żadna ocena nie czyta (`hq_module_l.module.lua:171`, `towns.script.tl:230`, `town_util.tl:746`, `town_util.tl:774`).
- Osiągnięcie **To nie ja** wymaga miasta, którego reputacja spada poniżej 1 % (`achievements.script.tl:295-301`).

```check
official: "Reputation reflects how the town and surrounding nature are treated. Landscaping, removing town buildings and breaking main connections to other towns can lower it, while celebrations and marketing campaigns can improve it. Reputation lost by removing trees can be recovered by planting new ones." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Te same przyczyny oraz usunięte skały, tunele, teren torów i dróg i nieuzyskane subsydia. Każde przerwane lub za długie połączenie główne kosztuje od razu 1/3; trzy zatrzymują miasto. Odzysk wynosi sam z siebie około 67 % na rok i około 200 % z kampanią reklamową, dwa razy tyle, ile pokazuje okno miasta (33 % i 100 %); kampania od razu nic nie daje. Sadzenie drzew znosi tylko stratę za drzewa. Premia Odzyskiwanie reputacji centrali nie działa w skryptach.
result: differs
```
