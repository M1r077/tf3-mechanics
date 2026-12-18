---
title: Przemysł
summary: Reguły produkcji, zapasy, parcele i rozbudowa, dlaczego zakład nie rośnie lub nie ma premii, kiedy nieużywany zakład się zamyka i jak pojawiają się nowe zakłady.
domain: industries
official: gamemanual:simulation:industriescargos
status: verified
updated: 2026-12-17
game: 40464
fact: 5 lat | bez załadunku i zużycia czyni zakład kandydatem do zamknięcia
fact: 1,1 % | szansy na rok przy Rzadko (domyślne), potem 730 dni odliczania
fact: +50–150 % | premii z towaru premiującego, stałej dla zakładu
fact: 3 miesiące | premii z jednej partii towaru premiującego
fact: ×2/3 – ×1,5 | Docelowe zagęszczenie przemysłu: nowych zakładów nie da się wyłączyć
---

Każdy zakład działa według **reguł**: „weź to z zapasów wejściowych, połóż tamto w zapasach wyjściowych”, stałą liczbę razy w roku. Zakłady surowcowe (kopalnie, gospodarstwa, odwierty) nie potrzebują wejścia; ich wielkość zależy od **parcel**. Dwie premie mogą mnożyć produkcję: **towar premiujący** (tylko zakłady surowcowe) i **pracownicy**.

## Reguły produkcji

- Reguła podaje towar zużyty i wytworzony w jednym cyklu oraz liczbę cykli w roku: cykl trwa rok ÷ ta liczba, krócej o premie w regułach produkcji (`industry_react_util.tl:51-57`). Sekcja Produkcja okna zakładu pokazuje to małymi liczbami.
- Liczba **Maks.** w oknie to: na cykl × cykle na rok × współczynnik wielkości (`rule.consumptionFactor`) × premie × ustawienie **Wydajność przemysłu**, dwa ostatnie tylko w regułach produkcji (`industry_util.tl:310-379`, `industry_util.tl:357-362`).
- **Wydajność przemysłu**: 50 %, 75 %, 100 %, 150 % lub 200 %. Ustawienia wstępne: Niski 150 %, Normalny 100 %, Wysoki 75 %, Bardzo wysoki 50 % (`difficulty_util.tl:41`, `difficulty_util.tl:93`, `difficulty_util.tl:120`, `difficulty_util.tl:148`, `difficulty_util.tl:175`, `mod.script.tl:211-212`).
- Przykład, Stalownia: 6 rudy żelaza + 6 węgla → 3 stal + 4 blacha, 121,7 cyklu w roku: 730 rudy żelaza i 730 węgla → 365 stali i 487 blachy (`steel_mill.con.lua:46-74`). Brak jednego wejścia zatrzymuje regułę.
- Fabryka konserw ma dwie reguły: ryby + blacha albo mięso + blacha (`food_factory.con.lua:46-77`).

```engine
Silnik wykonuje reguły. Może wydłużyć cykl: podpowiedź cyklu pokazuje wtedy „(+ … z powodu czasu dostawy)” (`industry_react_util.tl:61-76`). Kiedy i o ile, nie ma w skryptach, więc rzeczywista produkcja może zostać poniżej Maks.
```

## Zapasy

- Każdy towar ma własny zapas z limitem: np. Kopalnia węgla trzyma 100 narzędzi i 400 węgla, Stalownia 800 rudy żelaza, 800 węgla, 400 stali i 500 blachy (`coal_mine.con.lua:47-70`, `steel_mill.con.lua:46-74`).
- Zapasy nigdy się nie psują (`industryutil.lua:40-44`): towar czeka tak długo, jak trzeba.
- Pełny zapas wyjściowy nie zatrzymuje produkcji: nadwyżka jest wyrzucana (oficjalna wiki). Wykres **Przepływ towarów** pokazuje **Zużyte**, **Wyprodukowane** i **Zniszczone** (`industry_eow.script.tl:807-819`).
- Z parametrem budowy **Przybywa** ustawionym na Wył. reguły tracą wejścia, a zakład nie ma zapasów wejściowych (`industryutil.lua:321-329`, `industryutil.lua:425-429`, `industryutil.lua:474-484`).

## Parcele i rozbudowa

- Zakłady surowcowe i Hodowla bydła mają **parcele** (pola, szyby, wieże wiertnicze). Ich poziom to liczba parcel (`industryutil.lua:647-662`).
- Reguła rośnie z parcelami: produkcja na cykl × parcele ÷ **wszystkie parcele tego typu zakładu**, zaokrąglone, co najmniej 1. Wejścia maleją o tę samą część, zaokrąglone w górę, co najmniej 1, ale wcale, jeśli jedna produkcja zachowuje pełną ilość (na przykład produkcja 1, która nie może spaść niżej); reguły wzmocnienia nigdy nie są zmniejszane (`industryutil.lua:267-301`). Kopalnia węgla (8 typów parcel) z 4 parcelami robi 8 węgla na cykl zamiast 16.
- Każdy zakład dostaje maksimum: losowo między połową parcel a wszystkimi, albo Mały / Średni / Duży (50 / 75 / 100 %) z parametrem **Wielkość zakładu** (`industryutil.lua:564-582`). Kopalnia z maksimum 5 z 8 nigdy nie osiąga pełnej reguły.
- Przy Średni, jeśli 75 % po zaokrągleniu daje wszystkie parcele, maksimum to wszystkie parcele minus jedna (`industryutil.lua:568-571`). Nowy zakład zaczyna z parcelami, które silnik buduje przy postawieniu; jego poziom wynika z nich (`industryutil.lua:647-662`).
- Co pół roku **czasu gry** gra może dodać **jedną parcelę** (`industries_config.res.lua:5`, `industries.script.tl:308-314`). Używane jest pół standardowego roku, więc szybkość kalendarza nie zmienia częstotliwości (zobacz [Czas gry i kalendarz](time.html)).
- Szansa to (ocena − 25 %) ÷ 50 %, gdzie ocena = ocena produkcji × część produkcji, którą wywozisz (najwyżej 1): 25 % lub mniej nigdy, 75 % lub więcej zawsze (`industries.script.tl:315-326`).
- Zakład, którego towaru nie wywozisz, **nigdy więc nie rośnie**. Fabryki nie mają parcel i nigdy nie rosną.
- Przy maksimum okno pisze **Zakład przemysłowy jest rozwinięty maksymalnie.**; gdy budynki, tory lub drogi przeszkadzają, **Dalszy rozwój zakładu przemysłowego jest zablokowany.** (`industry_react_util.tl:588-602`, `industries.script.tl:69-94`). Żaden skrypt nie usuwa parcel; według oficjalnej wiki zburzone parcele obniżają produkcję.
- Skrypt gry pomija zakłady należące do ciebie, zakłady z ręcznym rozwojem i zakłady w odliczaniu do zamknięcia: nigdy nie dostają od niego parceli (`industries.script.tl:252-257`, `industries.script.tl:291-307`).
- Każdy zakład dostaje nowy wygląd od 1940 r. (platforma wiertnicza od 1950 r.). Po osiągnięciu tego roku udane losowanie wzrostu przebudowuje go w nowym wyglądzie zamiast dodać działkę (`industries.script.tl:16-34`, `industries.script.tl:328-338`). Przed tym rokiem zachowuje stare drogi, a platforma wiertnicza nie ma lądowiska dla śmigłowców (`industryutil.lua:49-62`, `industryutil.lua:163-166`).

Przykład, **Poręba**: 20 parcel, 8 drewna na cykl, 30,4 cyklu w roku (`forest.con.lua:57-69`, `forest.con.lua:78-101`). Na cykl robi 8 × parcele ÷ 20, zaokrąglone, co najmniej 1 (`industryutil.lua:273-283`):

| Parcele (poziom) | Drewno na cykl | Drewno na rok (Maks., bez premii, Wydajność 100 %) |
|---|---|---|
| 1–3 | 1 | 30 |
| 4–6 | 2 | 61 |
| 7–8 | 3 | 91 |
| 9–11 | 4 | 122 |
| 12–13 | 5 | 152 |
| 14–16 | 6 | 183 |
| 17–18 | 7 | 213 |
| 19–20 | 8 | 243 |

Produkcja rośnie skokami: nowa parcela nie zawsze podnosi produkcję.

## Dlaczego mój zakład nie rośnie?

```diagram ind_growth
```

1. **Towar nie jest wywożony**: ocena liczy część produkcji załadowaną do twoich pojazdów. Przy ocenie produkcji 100 % wywóz 25 % lub mniej nie daje szansy, 50 % daje szansę połowy, 75 % lub więcej parcelę co pół roku.
2. **Przy maksimum**: **Zakład przemysłowy jest rozwinięty maksymalnie.** Maksimum jest losowane przy budowie (od połowy do wszystkich parcel) i nigdy się nie zmienia.
3. **Zablokowany**: **Dalszy rozwój zakładu przemysłowego jest zablokowany.** Usuń drogi, tory lub budynki z miejsca następnej parceli (pokazanego w oknie).
4. **To nie zakład surowcowy**: fabryki nie mają parcel.
5. **Odliczanie do zamknięcia**, zakład należy do ciebie lub ma ręczny rozwój: brak wzrostu ze skryptu (wyżej).
6. **Brak produkcji**: zakład, który w roku nic nie wyprodukował, jest pomijany (`industries.script.tl:315-318`).

```tip scripts
**Żeby kopalnia lub farma rosła, wywoź co najmniej 75 % jej produkcji i trzymaj wysoką ocenę produkcji.** Szansa to ocena produkcji × wywieziona część: przy 25 % lub mniej nie ma nowej parceli; przy 75 % lub więcej i ocenie produkcji 100 % jedna co pół roku, aż do maksimum.
```

```engine
Ocena produkcji (getProductionRating), roczna produkcja i wywieziona ilość (getCargoOutputPerYear, getCargoShippedPerYear) oraz miejsce nowej parceli (makeIndustryExtendProposal) to wartości silnika.
```

## Towar premiujący

13 zakładów surowcowych ma drugą regułę, **premię**: 4 razy w roku bierze partię towaru premiującego z zapasu wejściowego i daje bonus, dopóki działa.

| Zakład | Parcele | Przy pełnej wielkości, na rok | Partia premii (4 na rok) | Źródło |
|---|---|---|---|---|
| Glinianka | 8 | 365 gliny | 12 narzędzi | `clay_pit.con.lua:45-85` |
| Kopalnia węgla | 8 | 320 węgla | 13 narzędzi | `coal_mine.con.lua:47-88` |
| Plantacja bawełny | 21 | 274 wełny | 17 nawozów | `cotton_farm.con.lua:45-101` |
| Gospodarstwo rolne | 20 | 274 zboża + 183 warzyw | 17 nawozów | `farm.con.lua:47-109` |
| Stawy rybackie | 18 | 263 ryb | 12 narzędzi | `fishing_grounds.con.lua:47-104` |
| Poręba | 20 | 243 drewna | 15 maszyn | `forest.con.lua:47-102` |
| Kopalnia rudy żelaza | 8 | 365 rudy żelaza | 15 maszyn | `iron_ore_mine.con.lua:47-87` |
| Platforma wiertnicza | 9 | 365 ropy surowej | 12 maszyn | `oil_platform.con.lua:49-100` |
| Kiwon | 14 | 548 ropy surowej | 15 maszyn | `oil_well.con.lua:47-97` |
| Kamieniołom | 7 | 365 kamienia | 12 narzędzi | `quarry.con.lua:47-86` |
| Plantacja kauczuku | 23 | 365 gumy | 17 nawozów | `rubber_farm.con.lua:44-105` |
| Pogłębiarka | 9 | 365 piasku | 15 maszyn | `sand_excavator.con.lua:47-95` |
| Piaskarnia | 8 | 365 piasku | 12 narzędzi | `sand_pit.con.lua:47-87` |

- Bonus jest losowany raz na zakład: **od +50 % do +150 %**, zaokrąglony do 1 % (`industryutil.lua:436-447`). Sekcja Premia pokazuje go jako „+X %” (`industry_util.tl:428-434`). Z parametrem **Współczynnik premii** wynosi zamiast tego +50 %, +75 %, +100 %, +125 % lub +150 % (`industryutil.lua:331-341`).
- Okno pokazuje premię jako aktywną, dopóki trwa ostatnia partia (3 miesiące), albo gdy tylko zapas zawiera pełną partię (`industry_util.tl:55-91`).
- Partia **nie** maleje z parcelami: mała kopalnia potrzebuje tylu narzędzi co duża (`industryutil.lua:269-271`).
- Obie premie się mnożą: produkcja × współczynnik pracowników × (1 + bonus premii) (`industry_util.tl:42-104`).

## Premia za pracowników

Połowa miejsc pracy (na przykład 10 z 20) musi być zajęta przez mieszkańców, którzy w ostatnich 2 latach **przyjechali twoimi liniami pasażerskimi** (`industry_productivity_util.tl:3`, `industry_productivity_util.tl:35-48`, `industry_productivity_util.tl:74`). Współczynnik jest losowy między ×1,5 a ×2,5, stały dla zakładu; budynek może ustalić własny (`industry_productivity_util.tl:58-72`). Pracownicy tylko przydzieleni się nie liczą. Szczegóły: [Pracownicy i premia za pracowników](workers.html).

## Dlaczego mój zakład nie ma premii?

1. **To nie zakład surowcowy**: fabryki nie mają reguły premii, tylko premię za pracowników (`steel_mill.con.lua:64-73`).
2. **Niepełna partia**: zapas musi zawierać pełną partię, np. 13 narzędzi dla Kopalni węgla. Poniżej 4 partii rocznie (52 narzędzia) premia gaśnie między dostawami.
3. **Zły towar**: narzędzia, maszyny lub nawozy zależnie od zakładu (tabela wyżej).
4. **Pracownicy**: przydzieleni to za mało; sekcja Premia liczy przyjazdy („12/10”) (`industry_react_util.tl:617-654`). Zobacz [Pracownicy i premia za pracowników](workers.html).

```tip scripts
**Żeby wzmocnienie nigdy nie stawało, dostarczaj co najmniej 4 pełne partie rocznie** (52 narzędzia dla kopalni węgla). Każda partia utrzymuje bonus przez 3 miesiące.
```

## Kiedy nieużywany zakład się zamyka?

```diagram ind_closure
```

Sprawdzenie odbywa się co 100 aktualizacji dla każdego zakładu (`industries.script.tl:242-243`):

1. **Kandydat**: żaden towar nie został **załadowany** do pojazdu ani **zużyty** przez **5 lat** (od budowy, jeśli nigdy) (`industry_spawn_util.tl:8-34`, `industries_config.res.lua:6`). Sama produkcja się nie liczy.
2. **Los**: kandydat jest losowany przy każdej kontroli z częścią rocznej szansy z ustawienia **Częstotliwość zamykania przemysłu** (tabela niżej), tak że w ciągu roku daje to tę szansę (`industries.script.tl:242-243`, `industries.script.tl:264-275`).
3. **Odliczanie**: pojawia się powiadomienie **Zamknięcie przemysłu**, z 2 latami (730 dni) czasu (`industries_config.res.lua:7`, `industry_close.script.tl:53-68`). Potem zakład jest usuwany razem z własnymi odcinkami drogi (`industries.script.tl:291-299`, `industries.script.tl:373-382`, `industry_util.tl:560-601`).
4. **Uratowany**: jeden załadunek lub zużycie w trakcie odliczania je przerywa (`industries.script.tl:278-281`). Przyjęcie dotacji **Zaopatrz zakład przemysłowy** lub **Przewieź pracowników** dla niego przerywa odliczanie, dopóki dotacja trwa (`subvention_util.tl:473-484`, `subvention_util.tl:478-483`). Nie zeruje to testu 5 lat (`industry_spawn_util.tl:21-25`): jeśli nic nie zostanie załadowane ani zużyte, zakład może zostać później oznaczony ponownie.

```tip scripts
**Powiadomienie Zamknięcie przemysłu? Jeden załadunek lub jedna dostawa w ciągu 730 dni je przerywa.** Przyjęcie dotacji Zaopatrz zakład przemysłowy lub Przewieź pracowników dla tego zakładu przerywa je, dopóki dotacja trwa, ale ładuj dalej: test 5 lat nie jest zerowany.
```

| Częstotliwość zamykania przemysłu | Szansa na rok jako kandydat | Połowa kandydatów oznaczona po | Ustawienie wstępne | Źródło |
|---|---|---|---|---|
| Nigdy | 0 | nigdy | Niski | `difficulty_util.tl:94` |
| Rzadko (domyślne) | 1,1 % | około 63 latach | Normalny | `difficulty_util.tl:121` |
| Czasem | 2,2 % | około 32 latach | Wysoki | `difficulty_util.tl:149` |
| Często | 4,4 % | około 16 latach | – | `difficulty_util.tl:37` |
| Bardzo często | 8,8 % | około 8 latach | Bardzo wysoki | `difficulty_util.tl:176` |

Szansa to 0,011 na rok × 0, 1, 2, 4 lub 8 (`mod.script.tl:184`, `mod.script.tl:217-218`, `difficulty_util.tl:37`). Zakłady należące do ciebie nigdy się nie zamykają, tak samo zakłady z ręcznym rozwojem; dopóki zamykanie jest wstrzymane (w grze podstawowej tylko w samouczku), żadne się nie zaczyna, a trwające odliczanie zostaje anulowane (`industries.script.tl:252-260`, `mission_sim.script.tl:825`, `mission_sim.script.tl:861`).

```engine
Co liczy się jako „załadowane” i „zużyte” (logi itemsLoaded i itemsConsumed, np. czy liczy się towar premiujący), flaga manualDevelopment i dlaczego zakłady z zajezdnią są pomijane (`industries.script.tl:284-290`), zależy od silnika. Tak samo, co silnik robi z regułą premii, która straciła wejście (Przybywa wył.).
```

## Nowe zakłady

Skrypt gry zamawia nowe zakłady, a silnik je umieszcza. Powiadomienie to **New Industry Founded**: "A visionary entrepreneur smells an opportunity for profit and has founded {industry}." (`industry_spawn.script.tl:19-21`); jego typ to **Industry Founded** (`industry_spawn.res.lua:6`).

- **Co pół roku standardowego** skrypt zamawia jeden nowy zakład, chyba że nowe zakłady są wyłączone (edytor map) (`industries_config.res.lua:8`, `industries.script.tl:129-137`, `industries.script.tl:347-351`).
- **Jaki typ**: silnik podaje docelową liczbę dla każdego typu. Skrypt przesuwa ją w połowie w stronę liczby zakładów tego typu, których naprawdę używasz (załadunek lub zużycie w ostatnich 5 latach, liczone według wielkości), i zostawia typy poniżej, najbardziej brakujący najpierw (`industries_config.res.lua:10`, `industry_spawn_util.tl:82-90`, `industry_spawn_util.tl:124-164`). Typy potrzebne miastom lub zabytkom idą pierwsze, a potrzebny typ, którego brak na mapie, przed wszystkimi (`industry_spawn_util.tl:229-272`).
- **Nowe zapotrzebowanie**: co 3 dni standardowe skrypt porównuje potrzeby miast i zabytków. Każda zmiana dodaje 5 zamówień, jedno co 3 dni, które zakładają tylko potrzebne typy brakujące na mapie (`industries_config.res.lua:9`, `industries.script.tl:143-191`).
- **Po zamknięciu** tego samego typu nie można założyć przez pół roku do roku (`industry_spawn_util.tl:3-4`, `industry_spawn_util.tl:92-111`, `industries.script.tl:300-304`).
- Jeśli żadnego typu nie brakuje, nic nie powstaje; miejsce wybiera silnik (`industry_spawn_util.tl:283-285`, `industries.script.tl:124`).

Co skrypty dają silnikowi (`mod.script.tl:140-145`, `mod.script.tl:179-181`, `mod.script.tl:209-210`):

| Wartość konfiguracji | Wartość | Znaczenie |
|---|---|---|
| spawnTargetTimeSpan | 50 × 365,25 standardowych dni | nazwany „czasem docelowym”: 50 standardowych lat czasu gry |
| spawnProbabilityExponent | 3,0 | wykładnik szansy pojawienia się (wzór w silniku) |
| spawnIndustries | wył. w edytorze map, wł. w grze | brak nowych zakładów w edytorze map |
| industryDensity | 1 × **Docelowe zagęszczenie przemysłu** | docelowa liczba zakładów |
| maxNumberPerArea, absoluteMinimum | 0,8 na km² (0,64 na konsolach), 24 | limit na powierzchnię i minimum (ich użycie leży po stronie silnika) |

**Docelowe zagęszczenie przemysłu** („Ustaw docelowe zagęszczenie zakładów przemysłowych na mapie.”): 5 stopni, ×2/3, ×5/6, ×1, ×1,2, ×1,5 (`difficulty_util.tl:55`, `difficulty_util.tl:85`).

- Jest w ustawieniach zaawansowanych, w części ekonomii (`advanced_settings.tl:287-291`), i nie należy do ustawień wstępnych od Niski do Bardzo wysoki (`difficulty_util.tl:90-199`).
- W menu nowej gry **Zagęszczenie przemysłu** (zakłady na starcie, te same 5 mnożników) ustawia **Docelowe zagęszczenie przemysłu** na ten sam stopień (`new_game_or_map_settings_page.tl:159-166`, `new_game_react_util.tl:288-296`). Jeśli chcesz, by się różniły, zmień potem cel w ustawieniach zaawansowanych.
- **Żadne ustawienie tego nie wyłącza**: najniższy stopień to ×2/3. Tylko edytor map nie ma nowych zakładów. Mody to potrafią.
- Szybkość: czas docelowy jest w standardowych dniach, jak wszystkie reguły czasu gry, więc szybkość kalendarza ani wstrzymany kalendarz nie powinny go spowalniać. Zmierzone przy wstrzymanym kalendarzu: w 1809 s czasu gry pojawiły się 3 nowe zakłady, co 760 s i 728 s, więc wstrzymany kalendarz ich nie zatrzymuje. Zmierzone za pomocą [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) w 3 grach (około 500 nowych zakładów): nowe zakłady pojawiały się co około **730 s** czasu gry przy każdej szybkości kalendarza (×4, ×1, ×0,5, ×0,25). To około 45 dni kalendarza przy ×0,25 i 2 lata przy ×4. Te pomiary pochodzą z 40444, zanim przejął to skrypt; 730 s jest bliskie pół roku standardowego (720 s przy 4 s na dzień), nowemu odstępowi (wywnioskowane).
- Poszukiwania zasobu (niżej) używają tego samego wywołania silnika z miastem, więc w silniku istnieje pojawienie się „koło miasta” (`company.script.tl:203`). Używa go też samouczek (`tutorial_init.tl:23-24`).

```engine
Jak silnik ustala docelową liczbę dla typu (Industry Target Density, powierzchnia mapy, miasta), gdzie trafia nowy zakład i czy 50 lat czasu docelowego oraz wykładnik 3 są jeszcze używane, zależy od silnika. Żaden skrypt nie wyjaśnia, czemu kilka zakładów jednego typu może powstać blisko siebie („dziewięć kopalni węgla obok siebie”).
```

### Poszukiwania zasobu

Atut firmy **Poszukiwania zasobu** szuka nowego zakładu tego zasobu koło wybranego przez ciebie miasta: jedna próba na miesiąc, z szansą rosnącą od 20 % do 60 %, przez 6 miesięcy (`company_util.tl:14-17`, `company.script.tl:300-308`, `company.script.tl:131-143`). Jeśli zasób ma kilka typów zakładów, są próbowane w losowej kolejności (`company.script.tl:186-207`). Jeśli wszystkie próby się nie udadzą, zezwolenie wraca (`company.script.tl:107-111`).

## Warto wiedzieć

- Wywoź z każdego zakładu surowcowego, który ma rosnąć: niewywieziona produkcja blokuje rozbudowę, niezależnie od premii.
- Dawaj towar premiujący największym kopalniom i gospodarstwom: partia kosztuje tyle samo, bonus rośnie z parcelami.
- Zapasy się nie psują: możesz dostarczyć towar premiujący z góry, do limitu zapasu (100).
- Premie zwiększają hałas i zanieczyszczenie: Kopalnia węgla przechodzi z 10 zanieczyszczenia na 15 z jedną premią i 20 z dwiema (`coal_mine.con.lua:99-117`).
- Mniej nowych zakładów: ustaw **Docelowe zagęszczenie przemysłu** na najniższy stopień w ustawieniach zaawansowanych; nie da się ustawić zera.
- Przy ustawieniu domyślnym nieużywany zakład zamyka się rzadko; przy Bardzo często ładuj coś od czasu do czasu.

```check
official: "No goods have been consumed/produced in the last 10 years. No goods have been shipped from this industry in the last 10 years. [...] For abandoned industries there is a countdown of 730 days before the industry is effectively closed." ([Industries and Cargo](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:industriescargos))
scripts: 5 lat, nie 10, a produkcja się nie liczy: tylko towar załadowany do pojazdu lub zużyty. Po 5 latach zakład jest tylko kandydatem: co roku jest oznaczany z szansą od 1,1 % (Rzadko) do 8,8 % (Bardzo często). Odliczanie trwa 730 dni, jak podano. Towar premiujący daje od +50 % do +150 % na zakład, w partiach działających 3 miesiące. Nowe zakłady: brak ustawienia wł./wył., tylko Docelowe zagęszczenie przemysłu od ×2/3 do ×1,5; żadnych w edytorze map.
result: differs
```
