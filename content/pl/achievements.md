---
title: Osiągnięcia
summary: Co skrypt gry sprawdza dla każdego osiągnięcia w Wolnej grze i kiedy, które liczą tylko pojazdy, ładunki i zwierzęta z gry podstawowej, a które sprawdzenia zostawia silnikowi.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | osiągnięć odblokowywanych przez sam skrypt gry
fact: 500 m | wysokość pierwszego wagonu pociągu na przystanku dla Transport górski
fact: < 1 % | reputacja miasta dla To nie ja
fact: 10 | zabytków, które muszą mieć to samo najbliższe miasto dla Centralizacja
---

Oficjalna wiki wymienia 41 osiągnięć. Skrypt gry (`achievements.script.tl`) sam odblokowuje **17** z nich i zasila **9 liczników między grami**; pozostałe (kampania, pogoda, wielkość miasta, magazyn, odsetki, boostery, samochody, 1900-2000, para w latach 2000.) są sprawdzane gdzie indziej, przez silnik lub platformę. Każde sprawdzenie najpierw pyta silnik, czy osiągnięcie da się jeszcze odblokować; o tym, czy blokują je mody lub ustawienia, decyduje silnik (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Osiągnięcia sprawdzane przez skrypt

| Osiągnięcie | Co sprawdza skrypt | Źródło |
|---|---|---|
| **Paczka przyszła** | jedna sztuka ładunku dociera do celu | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **Zapomoga** | jedno subsydium zrealizowane | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Seria subsydiów** | 10 subsydiów zrealizowanych bez nieudanego pomiędzy; nieudane subsydium zeruje licznik | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Opieka** | ocena dostaw miasta zmienia się na **Znakomite** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Budujemy nowy dom** | miasto awansuje o poziom | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Więcej, więcej!** | miasto zgłasza zapotrzebowanie na nowy typ ładunku | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **To nie ja** | Reputacja miasta **spada** poniżej **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Awans** | firma zdobywa rangę | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **Szczeble kariery** | firma osiąga najwyższą rangę | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Ogrodnictwo** | stawiasz drzewa, i tylko drzewa, w jednej budowie (nic nie usunięto, nie przez zalesianie) | `achievements.script.tl:413-444` |
| **Perfekcjonizm** | ta sama stacja zostaje wyburzona, odbudowana, wyburzona i odbudowana, w tej kolejności, bez budowy lub usunięcia innej stacji pomiędzy | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Centralizacja** | co najmniej 10 zabytków, łącznie z siedzibą, ma to samo najbliższe miasto | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Transport górski** | jeden z twoich pociągów przyjeżdża na przystanek z pierwszym wagonem wyżej niż **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Transport morski** | jeden z twoich helikopterów przylatuje na przystanek platformy wiertniczej | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Historyczna flota** | każdy model statku z gry podstawowej pływa jednocześnie na jednej z twoich linii wodnych | `achievements.script.tl:825-866` |
| **Bliskie spotkanie 3. stopnia** | klikasz UFO | `achievements.script.tl:883-896` |
| **Zegarmistrzostwo** | ręcznie zmieniasz porę dnia | `achievements.script.tl:929-934` |

- **Perfekcjonizm** liczy tylko budowę, która dodaje lub usuwa całą stację: dodanie peronu lub modułu do stacji się nie liczy (`achievements.script.tl:335-336`).
- **Centralizacja** liczy każdy zabytek w chwili ukończenia, dla miasta, które jest wtedy najbliżej; wyburzony zabytek wypada z liczby, a siedziba przechodzi do nowego najbliższego miasta, gdy ją rozbudujesz (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). Sprawdzenie odbywa się przy każdej zmianie liczby w mieście, więc miasto, które miało już 10 lub więcej, też je odblokowuje (`achievements.script.tl:806`).
- **Historyczna flota** jest sprawdzana tylko wtedy, gdy na przystanek przypływa model statku, który jeszcze nigdy się nie zatrzymał; patrzy na pojazdy twoich linii wodnych, nie na statki w zajezdni (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **To nie ja** wymaga Reputacji, nie innej oceny: zobacz [Reputacja miast](reputation.html).

```tip scripts
Transport górski sprawdza wysokość pierwszego wagonu, gdy pociąg się zatrzymuje, a nie wysokość budynku stacji. Zbuduj stację na górze powyżej 500 m i puść tam jeden pociąg.
```

## Liczniki między grami

Te liczniki przechodzą z gry do gry (przechowuje je platforma). Skrypt wysyła tylko to, co zmieniło się od ostatniego sprawdzenia.

| Licznik | Osiągnięcie | Co się liczy | Źródło |
|---|---|---|---|
| Długość tras | **Dookoła świata** | przyrost całkowitej długości w dzienniku (w km); nic nie jest odejmowane przy usuwaniu | `achievements.script.tl:593-605` |
| Populacja | **Populacja globalna** | przyrost populacji mapy, od populacji w chwili wczytania gry | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Pasażerowie | **Przewóz pasażerów** | pasażerowie, którzy ukończyli podróż na jednej z twoich linii | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Ładunek | **Najlepszy sport to transport** | dostarczone sztuki ładunku | `achievements.script.tl:625-631` |
| Klimaty | **Magnateria** | klimat mapy, gdy firma osiąga na niej najwyższą rangę | `achievements.script.tl:633-649` |
| Dochód | **Kasa to zło** | twój zsumowany dochód, w miliardach | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Typy ładunków | **Handel ponad wszystko** | każdy typ ładunku z gry podstawowej dostarczony raz | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Pojazdy | **Wszystkoizm** | każdy model pojazdu z gry podstawowej, który raz dotrze na przystanek | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Zwierzęta | **Miłość do zwierząt** | każde zwierzę z gry podstawowej, które raz klikniesz | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Pojazdy, ładunki i zwierzęta z modów nigdy nie liczą się do tych liczników: brane są tylko pliki gry podstawowej (`::/vehicle`, `::/cargos`, `::/animal`) (`achievements.script.tl:16-26`).
- Dla Wszystkoizm pojazd musi **dotrzeć na przystanek** linii; samo kupno nie wystarczy.

```engine
To, czy osiągnięcie da się jeszcze odblokować (isAchievementUnlockable), czy liczniki są wyłączone (areStatsDisabled), cele każdego licznika i 24 osiągnięcia spoza skryptu obsługują silnik i platforma. Oficjalna wiki mówi, że osiągnięcia są zwykle niedostępne z modami niekosmetycznymi lub z ustawieniami rozgrywki odbiegającymi od standardowych.
```

## Mody a osiągnięcia

Używanie modów samo w sobie **nie** wyłącza osiągnięć. Decydują o tym dwie rzeczy: czy każdy aktywny mod jest oznaczony jako **kosmetyczny** i czy ustawienia rozgrywki pozostają na standardowych wartościach.

- Każdy mod ma flagę `cosmetic` w swoim `mod.json`. Własna dokumentacja API gry (folder `api/tealdef`, pole `ModDesc.cosmetic`) mówi: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing" (jeśli mod jest czysto kosmetyczny, nadal można zdobywać osiągnięcia).
- Oficjalne DLC i misje kampanii też są modami i wszystkie są oznaczone jako kosmetyczne (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- Na stronie nowej gry i na stronie wczytywania gry gra sprawdza, czy lista aktywnych modów nadal pozwala na osiągnięcia (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). Jeśli nie, żółta etykieta obok poziomu trudności wyświetla **"Achievements cannot be earned (…)."** (nie można zdobywać osiągnięć), z powodem w nawiasie: **added mods** (dodane mody), **created with mods** (utworzony z modami, flaga poniżej) lub **foreign savegame** (zapis innego użytkownika) (`savegame_react_util.tl:923-969`).
- Każdy zapis gry ma też własną flagę (`achievementsEarnable`). Jeśli jest wyłączona, strona wczytywania również pokazuje tę żółtą etykietę, niezależnie od tego, jakie mody teraz wybierzesz (`savegame_react_util.tl:934-935`). Ponownie sprawdzany jest tylko mod, który wymusza włączenie osiągnięć (`savegame_react_util.tl:938-939`).
- Ustawienia rozgrywki (poziom trudności i pozostałe parametry gry) to drugi powód: przy wartościach odbiegających od standardowych poziom trudności jest pokazywany jako **Custom** (niestandardowy) (`difficulty_util.tl:201-229`), a według oficjalnej wiki osiągnięcia są niedostępne.

Gra z samymi modami kosmetycznymi i standardowymi ustawieniami nadal może więc zdobywać osiągnięcia. Jeden mod niekosmetyczny albo ustawienia odbiegające od standardowych wystarczą, by je zablokować, a zapis gry raz zablokowany pozostaje zablokowany.

```engine
To, które dokładnie ustawienia liczą się jako "odbiegające od standardowych" i kiedy ustawiana jest flaga zapisu gry, ustala silnik: nie ma tego w czytelnych plikach.
```

```tip scripts
Zasada samej gry jest jasna: osiągnięcia coś znaczą tylko wtedy, gdy wszyscy grają według tych samych reguł; inaczej po co to wszystko? Osiągnięcie zdobyte na naginanych zasadach nie jest tak naprawdę osiągnięciem. Skrypty blokują je, gdy tylko aktywny jest mod niekosmetyczny, a zapis gry, który raz został zablokowany, pozostaje zablokowany. Nie musisz sprawdzać każdego moda: jeśli obok poziomu trudności widać żółtą etykietę, osiągnięcia są wyłączone; jeśli nie, liczą się. Dobry sposób gry: zdobywaj osiągnięcia ze standardowymi ustawieniami i wyłącznie modami kosmetycznymi, a do modów zmieniających rozgrywkę i własnych ustawień używaj osobnych gier swobodnych lub piaskownicy.
```

## Warto wiedzieć

- Każde osiągnięcie „za pierwszym razem” jest porównywane z poprzednim sprawdzeniem: wymaga **nowego** zdarzenia w grze, w której osiągnięcie jest wciąż otwarte; stare subsydium lub ranga z zapisu nie liczą się ponownie (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Twoja ranga, subsydia i Reputacja są opisane w [Ranga firmy, zalety i centrala](company.html), [Subsydia](subsidies.html) i [Reputacja miast](reputation.html).

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: W skrypcie jest 17 osiągnięć i 9 liczników. Uściśla on oficjalne opisy: Opieka oznacza ocenę dostaw na poziomie Znakomite, To nie ja Reputację poniżej 1 %, Transport górski pierwszy wagon powyżej 500 m, Perfekcjonizm wyburzenie-odbudowę-wyburzenie-odbudowę tej samej stacji, a Historyczna flota wszystkie modele statków z gry podstawowej jednocześnie na liniach. Do liczników liczą się tylko pojazdy, ładunki i zwierzęta z gry podstawowej.
result: refines
```
