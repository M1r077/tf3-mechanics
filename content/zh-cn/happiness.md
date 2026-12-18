---
title: 乘客幸福度与舒适度
summary: 城镇的幸福度评价如何由不满意的出行者算出，每个车站建筑为舒适度增加多少，以及载具的舒适度从哪里来。
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | 大型客运主楼的舒适度
fact: ×2 | 城镇内部行程的权重
fact: 70 % | 正常难度下评价为 0 的不满意出行者比例
---

幸福度是城镇的六项评价之一。脚本取城镇中**不满意的出行者**所占比例，把它变成评价。单个出行者是否不满意（等待、行程时间、舒适度）由游戏引擎决定，而不是脚本。

## 幸福度评价

- 游戏统计城镇的出行者以及其中不满意的人数：城镇**内部**的行程计**两次**，往返城镇的行程计一次，居民和访客都一样（`town_util.tl:420-431`）。
- 出行者少于 15 人时按 15 人计算，这样有几个不满意的人的小城镇不会一下子被毁掉（`town_util.tl:432-435`）。
- 然后把不满意出行者的比例放在由**幸福度敏感度**设置决定的两个界限之间：等于或低于下限时评价为满分，等于或高于上限时为 0，两者之间均匀下降（`town_util.tl:436-443`）。

| 敏感度 | 预设 | 满分直到 | 评价为 0 自 | 来源 |
|---|---|---|---|---|
| 关 | - | 始终满分 | - | `town_util.tl:421-423` |
| ×0.5 | - | 20 % 不满意 | 84 % 不满意 | `difficulty_util.tl:46` |
| ×0.75 | 简单 | 2.5 % 不满意 | 77 % 不满意 | `difficulty_util.tl:112` |
| ×1 | 正常 | 0 % 不满意 | 70 % 不满意 | `difficulty_util.tl:140` |
| ×1.5 | 困难 | 0 % 不满意 | 59 % 不满意 | `difficulty_util.tl:167` |
| ×2 | 极难 | 0 % 不满意 | 49 % 不满意 | `difficulty_util.tl:194` |
| ×3 | - | 0 % 不满意 | 34 % 不满意 | `difficulty_util.tl:46` |

- 正常难度示例：35 % 的出行者不满意时，幸福度为 50 %。
- 和其他评价一样，六项中最低的一项决定城镇的增长（见 [城镇增长](towns.html)）。

## 车站舒适度

```diagram station_comfort
```

- 车站的舒适度为 **1 + 其建筑舒适度之和**（`modulesutil.lua:22-31`）。火车站、公交和有轨电车站、港口、机场和小型机场都使用这条规则（`modular_station.script.lua:1250`，`modular_terminal.script.lua:2913`，`harbor_modular.script.lua:330`，`airport.script.lua:894`，`airfield.script.lua:556`）。
- 建筑可以叠加：一座大型客运主楼加一座大型客运侧楼共 +45 %。
- 建造菜单显示为“舒适度：+x %”（`construction_desc_react_util.tl:119-121`，`construction_desc_react_util.tl:774-777`）。

| 建筑 | 舒适度 | 来源 |
|---|---|---|
| 火车站主楼：小型客运主楼 · 中型客运主楼 · 大型客运主楼 | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`，`main_building_2_era_a.module.lua:122`，`main_building_3_era_a.module.lua:245` |
| 火车站侧楼：小型客运侧楼 · 中型客运侧楼 · 大型客运侧楼 | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`，`side_building_2_era_a.module.lua:139`，`side_building_3_era_a.module.lua:213` |
| 公交和有轨电车站：小型候车楼 · 大型候车楼 | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`，`era_a_passenger_building_20_20.module.lua:129` |
| 港口：小型建筑 · 大型建筑 · 大型主楼 | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`，`passenger_dock_50_50.module.lua:181`，`passenger_dock_100_50.module.lua:258` |

- 每个建筑的 B 和 C 时代与 A 时代数值相同。
- 车站舒适度能让等待的乘客保持多大程度的满意由引擎决定。在这次平衡调整（版本说明 40459 和 40464）之前创建的游戏保留旧的强度 ×1（`mod.script.tl:14-15`，`mod.script.tl:271-273`）；较新的游戏使用一个更强的数值，它不在脚本中（未知）。

## 载具舒适度

- 每种载具型号有自己的舒适度。没有设置的型号会得到默认值：火车、公交和有轨电车 0.5，飞机 0.2，船舶 0.7（`base_mod.lua:46-61`）。
- 对于火车，**舒适度** 条取有座位部分中最低的舒适度；机车不会拉低它（`vehicle_store_util.tl:311-314`）。
- 磨损的载具会失去舒适度（见 [载具](vehicles.html)）。
- 三座地标为所在城镇的一类载具提供 +25 % 舒适度：船舶博物馆（船舶）、新天鹅堡（道路载具）、歌剧院（火车）（见 [地标](landmarks.html)）。

## 须知

- **车站拥挤**：游戏会警告“站过度拥挤，乘客将陆续离开。”（`overcrowding.script.tl:26-29`）。
- 乘客满意度图层和居民窗口显示谁不满意；脚本只读取总数。

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: 评价来自不满意出行者的比例，城镇内部行程计两次，至少按 15 人计算；界限由幸福度敏感度决定；车站舒适度 = 1 + 其建筑之和（每座 +5 % 到 +30 %）；单个出行者为何不满意由引擎决定。
result: refines
```
