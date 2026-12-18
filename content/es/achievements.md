---
title: Logros
summary: Qué comprueba el script del juego para cada logro de la partida libre y cuándo, cuáles cuentan solo vehículos, carga y animales del juego base, y qué comprobaciones se dejan al motor.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | logros que desbloquea el propio script del juego
fact: 500 m | altura del primer vagón de un tren en una parada para Escala en la cima
fact: < 1 % | de Reputación de la localidad para Yo no he sido
fact: 10 | monumentos que deben tener la misma localidad más cercana para Centralizado
---

La wiki oficial lista 41 logros. El script del juego (`achievements.script.tl`) desbloquea **17** de ellos por sí mismo y alimenta **9 contadores entre partidas**; los demás (campaña, clima, tamaño de las localidades, almacén, intereses, potenciadores, coches, 1900-2000, vapor en los años 2000) se comprueban en otro sitio, en el motor o en la plataforma. Cada comprobación pregunta primero al motor si el logro aún puede desbloquearse; allí se decide si los mods o los ajustes lo bloquean (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Logros comprobados por el script

| Logro | Qué comprueba el script | Fuente |
|---|---|---|
| **Paquete entregado** | una unidad de carga llega a su destino | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **En nombre de...** | una subvención completada | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Racha de subvenciones** | 10 subvenciones completadas sin ninguna fallida entre ellas; una subvención fallida pone la cuenta a 0 | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Que no falte de nada** | la valoración de entregas de una localidad pasa a **Excelente** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Desarrollo urbano** | una localidad sube de nivel | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Demanda en aumento** | una localidad obtiene la demanda de un nuevo tipo de carga | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **Yo no he sido** | la Reputación de una localidad **baja** por debajo del **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Ascenso** | la empresa sube un rango | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **La cima del escalafón** | la empresa alcanza el rango más alto | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Paisajista** | colocas árboles, y solo árboles, en una construcción (nada retirado, no por reforestación) | `achievements.script.tl:413-444` |
| **Perfeccionista** | la misma estación se derriba, se reconstruye, se derriba y se reconstruye, en ese orden, sin que se construya o retire otra estación entre medias | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Centralizado** | al menos 10 monumentos, incluida tu sede, tienen la misma localidad más cercana | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Escala en la cima** | uno de tus trenes llega a una parada con su primer vagón a más de **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Alta mar** | uno de tus helicópteros llega a una parada de una plataforma petrolífera | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Flota patrimonial** | todos los modelos de barco del juego base circulan a la vez en tus líneas de barcos | `achievements.script.tl:825-866` |
| **Encuentros en la tercera fase** | haces clic en un ovni | `achievements.script.tl:883-896` |
| **Cronometrista** | cambias la hora del día a mano | `achievements.script.tl:929-934` |

- **Perfeccionista** solo cuenta una construcción que añade o retira una estación entera: añadir un andén o un módulo a una estación no cuenta (`achievements.script.tl:335-336`).
- **Centralizado** cuenta cada monumento cuando se termina, para la localidad más cercana en ese momento; un monumento derribado sale de la cuenta, y la sede pasa a su nueva localidad más cercana cuando la amplías (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). La comprobación se hace cada vez que cambia la cuenta de una localidad, así que una que ya tenía 10 o más también lo desbloquea (`achievements.script.tl:806`).
- **Flota patrimonial** solo se comprueba cuando un modelo de barco que nunca ha parado llega a una parada; mira los vehículos de tus líneas de barcos, no los barcos en un depósito (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **Yo no he sido** necesita la Reputación, no otra valoración: ver [Reputación de las localidades](reputation.html).

```tip scripts
Escala en la cima comprueba la altura del primer vagón cuando el tren se detiene, no la altura del edificio de la estación. Construye la estación en una montaña por encima de 500 m y haz que un tren llegue allí.
```

## Contadores entre partidas

Continúan de una partida a otra (la plataforma los guarda). El script solo envía lo que ha cambiado desde la última comprobación.

| Contador | Logro | Qué cuenta | Fuente |
|---|---|---|---|
| Longitud de vías | **Vuelta al mundo** | el aumento de la longitud total del registro (en km); no se resta nada al derribar | `achievements.script.tl:593-605` |
| Población | **Población global** | el aumento de la población del mapa, desde la población al cargar la partida | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Pasajeros | **Líder de los pasajeros** | pasajeros que terminaron un viaje en una de tus líneas | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Carga | **Líder del cargamento** | unidades de carga entregadas | `achievements.script.tl:625-631` |
| Climas | **Magnate de magnates** | el clima del mapa, cuando la empresa alcanza allí el rango más alto | `achievements.script.tl:633-649` |
| Ingresos | **Dinero por doquier** | tus ingresos sumados, en miles de millones | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Tipos de carga | **Líder en ventas** | cada tipo de carga del juego base entregado una vez | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Vehículos | **Derroche de conocimiento** | cada modelo de vehículo del juego base que llega una vez a una parada | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Animales | **Amante de los animales** | cada animal del juego base en el que haces clic una vez | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Los vehículos, la carga y los animales de mods nunca cuentan para estos contadores: solo se toman archivos del juego base (`::/vehicle`, `::/cargos`, `::/animal`) (`achievements.script.tl:16-26`).
- Para Derroche de conocimiento un vehículo debe **llegar a una parada** de una línea; comprarlo no basta.

```engine
Si un logro aún puede desbloquearse (isAchievementUnlockable), si los contadores están desactivados (areStatsDisabled), los objetivos de cada contador y los 24 logros que no están en el script los gestionan el motor y la plataforma. La wiki oficial dice que los logros en general no están disponibles con mods no cosméticos o con ajustes de juego distintos de los valores estándar.
```

## Mods y logros

Usar mods **no** desactiva los logros por sí solo. Dos cosas lo deciden: si cada mod activo está marcado como **cosmético** y si los ajustes de juego se mantienen en los valores estándar.

- Cada mod tiene un indicador `cosmetic` en su `mod.json`. La documentación de la API del juego (carpeta `api/tealdef`, campo `ModDesc.cosmetic`) dice: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing" (si el mod es puramente cosmético, sigue permitiendo conseguir logros).
- Los DLC oficiales y las misiones de campaña también son mods, y todos están marcados como cosméticos (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- En la página de nueva partida y en la de cargar partida, el juego comprueba si la lista de mods activos sigue permitiendo logros (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). Si no, una etiqueta amarilla junto a la dificultad dice **"Achievements cannot be earned (…)."** (no se pueden conseguir logros), con el motivo entre paréntesis: **added mods** (mods añadidos), **created with mods** (creada con mods, el indicador de abajo) o **foreign savegame** (partida de otro usuario) (`savegame_react_util.tl:923-969`).
- Cada partida guardada también tiene su propio indicador (`achievementsEarnable`). Si está desactivado, la página de carga muestra también esta etiqueta amarilla, elijas los mods que elijas ahora (`savegame_react_util.tl:934-935`). Solo se vuelve a comprobar un mod que fuerce la reactivación de los logros (`savegame_react_util.tl:938-939`).
- Los ajustes de juego (dificultad y los demás parámetros de partida) son una segunda razón: con valores distintos de los estándar, la dificultad aparece como **Custom** (personalizada) (`difficulty_util.tl:201-229`) y, según la wiki oficial, los logros no están disponibles.

Así que una partida solo con mods cosméticos y ajustes estándar puede seguir consiguiendo logros. Un solo mod no cosmético, o ajustes distintos de los valores estándar, basta para bloquearlos, y una partida guardada bloqueada una vez sigue bloqueada.

```engine
Qué ajustes cuentan exactamente como «distintos de los valores estándar», y cuándo se fija el indicador de la partida guardada, lo decide el motor: no está en los archivos legibles.
```

```tip scripts
La regla del propio juego es clara: los logros solo significan algo cuando todos juegan con las mismas reglas; si no, ¿qué sentido tiene? Un logro conseguido saltándose las reglas no es realmente un logro. Los scripts los bloquean en cuanto hay activo un mod no cosmético, y una partida guardada sigue bloqueada si alguna vez lo estuvo. No hace falta revisar cada mod: si aparece la etiqueta amarilla junto a la dificultad, los logros están desactivados; si no, cuentan. Una buena forma de jugar: consigue los logros con los ajustes estándar y solo mods cosméticos, y usa partidas libres o sandbox aparte para los mods de jugabilidad y los ajustes personalizados.
```

## Conviene saber

- Cada logro de «primera vez» se comprueba respecto a la comprobación anterior: necesita un evento **nuevo** en una partida en la que el logro sigue abierto; una subvención o un rango antiguos de una partida guardada no cuentan otra vez (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Tu rango, las subvenciones y la Reputación se explican en [Rango de la empresa, ventajas y sede central](company.html), [Subvenciones](subsidies.html) y [Reputación de las localidades](reputation.html).

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 17 logros y 9 contadores están en el script. Precisa los textos oficiales: Que no falte de nada significa que la valoración de entregas llega a Excelente, Yo no he sido una Reputación por debajo del 1 %, Escala en la cima el primer vagón por encima de 500 m, Perfeccionista derribar-reconstruir-derribar-reconstruir la misma estación, y Flota patrimonial todos los modelos de barco del juego base en líneas a la vez. Solo los vehículos, la carga y los animales del juego base cuentan para los contadores.
result: refines
```
