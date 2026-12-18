---
title: Achievements
summary: What the game script checks for each Free Game achievement and when, which ones count only base-game vehicles, cargo and animals, and which checks are left to the engine.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | achievements unlocked by the game script itself
fact: 500 m | height of the first wagon of a train at a stop for Summit Stopover
fact: < 1 % | town reputation for It Wasn't Me
fact: 10 | landmarks that must have the same closest town for Centralized
---

The official wiki lists 41 achievements. The game script (`achievements.script.tl`) unlocks **17** of them itself and feeds **9 cross-game counters**; the others (campaign, weather, town size, warehouse, interest, boosters, cars, 1900-2000, steam in the 2000s) are checked elsewhere, by the engine or the platform. Every check first asks the engine whether the achievement can still be unlocked; whether mods or settings block it is decided there (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Achievements checked by the script

| Achievement | What the script checks | Source |
|---|---|---|
| **Package Arrived** | one cargo item reaches its destination | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **On Behalf Of** | one subsidy completed | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Subsidy Streak** | 10 subsidies completed with no failed one between them; a failed subsidy resets the count to 0 | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Caretaker** | a town's delivery rating changes to **Excellent** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Urban Development** | a town levels up | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Increased Demand** | a town gets a new cargo type demand | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **It Wasn't Me** | a town's Reputation goes **down** to below **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Promotion** | the company gains a rank | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **Career Ladder** | the company reaches the highest rank | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Landscaper** | you place trees, and only trees, in one build (nothing removed, not by reforestation) | `achievements.script.tl:413-444` |
| **Perfectionist** | the same station is demolished, rebuilt, demolished and rebuilt, in that order, with no other station built or removed between | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Centralized** | at least 10 landmarks, your headquarters included, have the same closest town | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Summit Stopover** | one of your trains arrives at a stop with its first wagon higher than **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Offshore** | one of your helicopters arrives at a stop of an oil platform | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Heritage Fleet** | every ship model of the base game is running on one of your ship lines at the same time | `achievements.script.tl:825-866` |
| **Encounter of the 3rd Kind** | you click a UFO | `achievements.script.tl:883-896` |
| **Timekeeper** | you change the time of day by hand | `achievements.script.tl:929-934` |

- **Perfectionist** only counts a build that adds or removes one whole station: adding a platform or a module to a station does not count (`achievements.script.tl:335-336`).
- **Centralized** counts each landmark when it is finished, for the town closest to it at that moment; a demolished landmark leaves the count, and the headquarters is moved to its new closest town when you upgrade it (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). The check runs whenever a town's count changes, so a town that already had 10 or more also unlocks it (`achievements.script.tl:806`).
- **Heritage Fleet** is only checked when a ship model that has never stopped before arrives at a stop; it looks at the vehicles of your ship lines, not at ships in a depot (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **It Wasn't Me** needs Reputation, not another rating: see [Reputation](reputation.html).

```tip scripts
Summit Stopover checks the height of the first wagon when the train stops, not the height of the station building. Build the station on a mountain above 500 m and run one train there.
```

## Cross-game counters

These go on from game to game (the platform stores them). The script only sends what changed since the last check.

| Counter | Achievement | What counts | Source |
|---|---|---|---|
| Track length | **Around the World** | the growth of the logbook's total length (in km); nothing is taken off when you remove | `achievements.script.tl:593-605` |
| Population | **Global Population** | the growth of the map's population, from the population when the game was loaded | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Passengers | **Passenger Pioneer** | passengers who finished a trip on one of your lines | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Cargo | **Cargo Pioneer** | cargo items delivered | `achievements.script.tl:625-631` |
| Climates | **Tycoon of Tycoons** | the climate of the map, when the company reaches the highest rank there | `achievements.script.tl:633-649` |
| Income | **Evil Money** | your income added up, in billions | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Cargo types | **Master Salesman** | each base-game cargo type delivered once | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Vehicles | **Connoisseur** | each base-game vehicle model that arrives at a stop once | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Animals | **Animal Lover** | each base-game animal you click once | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Vehicles, cargo and animals from mods never count for these counters: only files of the base game (`::/vehicle`, `::/cargos`, `::/animal`) are taken (`achievements.script.tl:16-26`).
- For Connoisseur a vehicle must **arrive at a stop** of a line; buying it is not enough.

```engine
Whether an achievement can still be unlocked (isAchievementUnlockable), whether the counters are switched off (areStatsDisabled), the targets of each counter and the 24 achievements not in the script are handled by the engine and the platform. The official wiki says achievements are generally unavailable with non-cosmetic mods or with gameplay settings away from the standard values.
```

## Mods and achievements

Using mods does **not** switch achievements off by itself. Two things decide it: whether each active mod is marked **cosmetic**, and whether the gameplay settings stay at the standard values.

- Every mod has a `cosmetic` flag in its `mod.json`. The game's own API documentation (folder `api/tealdef`, field `ModDesc.cosmetic`) says: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing".
- The official DLCs and campaign missions are mods too, and all of them are marked cosmetic (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- In the new game page and in the load game page, the game asks whether the list of active mods still allows achievements (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). If not, a yellow label next to the difficulty says **"Achievements cannot be earned (…)."**, with the reason in brackets: **added mods**, **created with mods** (the savegame flag below) or **foreign savegame** (a save first played by another user) (`savegame_react_util.tl:923-969`).
- Each savegame also keeps its own flag (`achievementsEarnable`). If it is off, the load page shows this yellow label too, whatever mods you pick now (`savegame_react_util.tl:934-935`). Only a mod that forces achievements back on is checked again (`savegame_react_util.tl:938-939`).
- The gameplay settings (difficulty and the other game parameters) are a second reason: with values away from the standard ones the difficulty shows as **Custom** (`difficulty_util.tl:201-229`) and, per the official wiki, achievements are unavailable.

So a game with only cosmetic mods and standard settings can still earn achievements. One non-cosmetic mod, or settings away from the standard values, is enough to block them, and a savegame that was blocked once stays blocked.

```engine
Which settings exactly count as "away from the standard values", and when the savegame flag is set, is decided by the engine: not in the readable files.
```

```tip scripts
The game's own rule is clear: achievements only mean something when everyone plays by the same rules; otherwise, what's the point? An achievement earned with the rules bent isn't really an achievement. The scripts block them as soon as a non-cosmetic mod is active, and keep a savegame blocked once it was. You don't need to check each mod: if the yellow label next to the difficulty is shown, achievements are off; if it isn't, they count. A good way to play: earn the achievements with the standard settings and cosmetic mods only, and use separate free or sandbox games for gameplay mods and custom settings.
```

## Good to know

- Each "first time" achievement is checked against the previous check: it needs a **new** event in a game where the achievement is still open, an old subsidy or rank from a save does not count again (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Your rank, subsidies and Reputation are explained in [Company rank, perks and headquarters](company.html), [Subsidies](subsidies.html) and [Reputation](reputation.html).

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 17 achievements and 9 counters are in the script. It refines the official texts: Caretaker means the delivery rating reaching Excellent, It Wasn't Me a Reputation below 1 %, Summit Stopover the first wagon above 500 m, Perfectionist demolish-rebuild-demolish-rebuild of the same station, and Heritage Fleet all base-game ship models on lines at once. Only base-game vehicles, cargo and animals count for the counters.
result: refines
```
