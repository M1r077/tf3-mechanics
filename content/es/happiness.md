---
title: Felicidad y comodidad de los pasajeros
summary: Cómo se calcula la calificación Felicidad de la localidad a partir de los viajeros descontentos, qué añade cada edificio de estación a la comodidad y de dónde viene la comodidad de los vehículos.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | de comodidad del Edificio principal de pasajeros grande
fact: ×2 | de peso para los viajes dentro de la localidad
fact: 70 % | de viajeros descontentos dan 0 en Normal
---

La Felicidad es una de las seis calificaciones de la localidad. Los scripts toman la proporción de **viajeros descontentos** de la localidad y la convierten en una calificación. Si un viajero concreto está descontento (espera, tiempo de viaje, comodidad) lo decide el motor del juego, no los scripts.

## La calificación Felicidad

- El juego cuenta los viajeros de la localidad y cuántos de ellos están descontentos: los viajes **dentro** de la localidad cuentan **dos veces**, los viajes hacia y desde la localidad una vez, tanto residentes como visitantes (`town_util.tl:420-431`).
- Por debajo de 15 viajeros el juego cuenta 15, así una localidad pequeña con unos pocos descontentos no se arruina de golpe (`town_util.tl:432-435`).
- La proporción de viajeros descontentos se sitúa luego entre dos límites fijados por el ajuste **Susceptibilidad a la felicidad**: en el límite inferior o por debajo la calificación es máxima, en el límite superior o por encima es 0, y entre ambos baja de forma regular (`town_util.tl:436-443`).

| Susceptibilidad | Nivel predefinido | Calificación máxima hasta | Calificación 0 desde | Fuente |
|---|---|---|---|---|
| No | - | siempre máxima | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % descontentos | 84 % descontentos | `difficulty_util.tl:46` |
| ×0,75 | Fácil | 2,5 % descontentos | 77 % descontentos | `difficulty_util.tl:112` |
| ×1 | Normal | 0 % descontentos | 70 % descontentos | `difficulty_util.tl:140` |
| ×1,5 | Difícil | 0 % descontentos | 59 % descontentos | `difficulty_util.tl:167` |
| ×2 | Muy difícil | 0 % descontentos | 49 % descontentos | `difficulty_util.tl:194` |
| ×3 | - | 0 % descontentos | 34 % descontentos | `difficulty_util.tl:46` |

- Ejemplo en Normal: un 35 % de viajeros descontentos da una Felicidad del 50 %.
- Como con las otras calificaciones, la más baja de las seis fija el crecimiento de la localidad (ver [Crecimiento de las localidades](towns.html)).

## Comodidad de las estaciones

```diagram station_comfort
```

- La comodidad de una estación es **1 + la suma de la comodidad de sus edificios** (`modulesutil.lua:22-31`). Estaciones de tren, estaciones de autobús y tranvía, puertos, aeropuertos y aeródromos usan todos esta regla (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Los edificios se suman: un Edificio principal de pasajeros grande y un Edificio secundario de pasajeros grande dan +45 %.
- El menú de construcción lo muestra como "Comodidad: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Edificio | Comodidad | Fuente |
|---|---|---|
| Estación de tren, edificio principal: Edificio principal de pasajeros pequeño · mediano · grande | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Estación de tren, edificio secundario: Edificio secundario de pasajeros pequeño · mediano · grande | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Estación de autobús y tranvía: Edificio de pasajeros pequeño · grande | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Puerto: Edificio pequeño · Edificio grande · Edificio principal grande | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- Las épocas B y C de cada edificio tienen el mismo valor que la época A.
- Cuánto mantiene contento la comodidad de la estación a un pasajero que espera lo fija el motor. Las partidas creadas antes de este cambio de equilibrio (notas de versión 40459 y 40464) conservan la fuerza antigua ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); las partidas más nuevas usan un valor más fuerte que no está en los scripts (desconocido).

## Comodidad de los vehículos

- Cada modelo de vehículo tiene su propia comodidad. Un modelo que no fija ninguna recibe un valor por defecto: 0,5 para trenes, autobuses y tranvías, 0,2 para aviones, 0,7 para barcos (`base_mod.lua:46-61`).
- En un tren, la barra **Comodidad** usa la comodidad más baja de las partes con asientos; la locomotora no la baja (`vehicle_store_util.tl:311-314`).
- Un vehículo desgastado pierde comodidad (ver [Vehículos](vehicles.html)).
- Tres monumentos dan +25 % de comodidad a un tipo de vehículo de su localidad: Barco museo (barcos), Castillo de Neuschwanstein (vehículos de carretera), Teatro de ópera (trenes) (ver [Monumentos](landmarks.html)).

## Bueno saber

- **Estaciones abarrotadas**: el juego avisa "La estación está saturada. Los pasajeros se marcharán." (`overcrowding.script.tl:26-29`).
- La capa de satisfacción de pasajeros y la ventana de residentes muestran quién está descontento; los scripts solo leen los totales.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Calificación según la proporción de viajeros descontentos, viajes dentro de la localidad contados dos veces, al menos 15 contados; límites fijados por la Susceptibilidad a la felicidad; comodidad de la estación = 1 + la suma de sus edificios (de +5 % a +30 % cada uno); por qué un viajero está descontento lo decide el motor.
result: refines
```
