---
title: 乘客快樂度與舒適度
summary: 城鎮的快樂度評價如何由不滿意的旅客算出，每個車站建築為舒適度增加多少，以及車輛的舒適度從哪裡來。
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | 大型主建築的舒適度
fact: ×2 | 城鎮內部行程的權重
fact: 70 % | 普通難度下評價為 0 的不滿意旅客比例
---

快樂度是城鎮的六項評價之一。腳本取城鎮中**不滿意的旅客**所占比例，把它變成評價。單一旅客是否不滿意（等待、行程時間、舒適度）由遊戲引擎決定，而不是腳本。

## 快樂度評價

- 遊戲統計城鎮的旅客以及其中不滿意的人數：城鎮**內部**的行程計**兩次**，往返城鎮的行程計一次，居民和訪客都一樣（`town_util.tl:420-431`）。
- 旅客少於 15 人時以 15 人計算，這樣有幾個不滿意的人的小城鎮不會一下子被毀掉（`town_util.tl:432-435`）。
- 接著把不滿意旅客的比例放在由**快樂度靈敏度**設定決定的兩個界限之間：等於或低於下限時評價為滿分，等於或高於上限時為 0，兩者之間均勻下降（`town_util.tl:436-443`）。

| 靈敏度 | 預設 | 滿分直到 | 評價為 0 自 | 來源 |
|---|---|---|---|---|
| 關閉 | - | 始終滿分 | - | `town_util.tl:421-423` |
| ×0.5 | - | 20 % 不滿意 | 84 % 不滿意 | `difficulty_util.tl:46` |
| ×0.75 | 簡單 | 2.5 % 不滿意 | 77 % 不滿意 | `difficulty_util.tl:112` |
| ×1 | 普通 | 0 % 不滿意 | 70 % 不滿意 | `difficulty_util.tl:140` |
| ×1.5 | 困難 | 0 % 不滿意 | 59 % 不滿意 | `difficulty_util.tl:167` |
| ×2 | 極度困難 | 0 % 不滿意 | 49 % 不滿意 | `difficulty_util.tl:194` |
| ×3 | - | 0 % 不滿意 | 34 % 不滿意 | `difficulty_util.tl:46` |

- 普通難度範例：35 % 的旅客不滿意時，快樂度為 50 %。
- 和其他評價一樣，六項中最低的一項決定城鎮的成長（見 [城鎮成長](towns.html)）。

## 車站舒適度

```diagram station_comfort
```

- 車站的舒適度為 **1 + 其建築舒適度之和**（`modulesutil.lua:22-31`）。火車站、公車和電車站、港口、機場和小型機場都使用這條規則（`modular_station.script.lua:1250`，`modular_terminal.script.lua:2913`，`harbor_modular.script.lua:330`，`airport.script.lua:894`，`airfield.script.lua:556`）。
- 建築可以疊加：一座大型主建築加一座大型附屬建築共 +45 %。
- 建造選單顯示為「舒適度：+x %」（`construction_desc_react_util.tl:119-121`，`construction_desc_react_util.tl:774-777`）。

| 建築 | 舒適度 | 來源 |
|---|---|---|
| 火車站主建築：小型主建築 · 中型主建築 · 大型主建築 | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`，`main_building_2_era_a.module.lua:122`，`main_building_3_era_a.module.lua:245` |
| 火車站附屬建築：小型附屬建築 · 中型附屬建築 · 大型附屬建築 | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`，`side_building_2_era_a.module.lua:139`，`side_building_3_era_a.module.lua:213` |
| 公車和電車站：小型乘客建築 · 大型乘客建築 | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`，`era_a_passenger_building_20_20.module.lua:129` |
| 港口：小型建築 · 大型建築 · 大型主建築 | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`，`passenger_dock_50_50.module.lua:181`，`passenger_dock_100_50.module.lua:258` |

- 每個建築的 B 和 C 時代與 A 時代數值相同。
- 車站舒適度能讓等待的乘客保持多大程度的滿意由引擎決定。在這次平衡調整（版本說明 40459 和 40464）之前建立的遊戲保留舊的強度 ×1（`mod.script.tl:14-15`，`mod.script.tl:271-273`）；較新的遊戲使用一個更強的數值，它不在腳本中（未知）。

## 車輛舒適度

- 每種車輛型號有自己的舒適度。沒有設定的型號會得到預設值：火車、公車和電車 0.5，飛機 0.2，船舶 0.7（`base_mod.lua:46-61`）。
- 對於火車，**舒適度** 條取有座位部分中最低的舒適度；機車不會拉低它（`vehicle_store_util.tl:311-314`）。
- 磨損的車輛會失去舒適度（見 [車輛](vehicles.html)）。
- 三座地標為所在城鎮的一類車輛提供 +25 % 舒適度：船舶博物館（船舶）、新天鵝堡（道路車輛）、歌劇院（火車）（見 [地標](landmarks.html)）。

## 須知

- **車站擁擠**：遊戲會警告「站內過度擁擠，乘客將會離開。」（`overcrowding.script.tl:26-29`）。
- 乘客滿意度圖層和居民視窗顯示誰不滿意；腳本只讀取總數。

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: 評價來自不滿意旅客的比例，城鎮內部行程計兩次，至少以 15 人計算；界限由快樂度靈敏度決定；車站舒適度 = 1 + 其建築之和（每座 +5 % 到 +30 %）；單一旅客為何不滿意由引擎決定。
result: refines
```
