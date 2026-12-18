---
title: 成就
summary: 游戏脚本对每个自由游戏成就检查什么、何时检查，哪些成就只计入基础游戏的载具、货物和动物，以及哪些检查交给引擎。
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | 由游戏脚本自己解锁的成就
fact: 500 m | 高峰停靠中列车停站时第一节车厢的高度
fact: < 1 % | 不是我的错所需的城镇声誉
fact: 10 | 集中建设中最近城镇必须相同的地标数
---

官方 wiki 列出了 41 个成就。游戏脚本 (`achievements.script.tl`) 自己解锁其中 **17** 个，并为 **9 个跨游戏计数器**提供数据；其余的（战役、天气、城镇规模、仓库、利息、增益、汽车、1900-2000、2000 年代的蒸汽）在别处由引擎或平台检查。每次检查都先询问引擎该成就是否仍可解锁；模组或设置是否阻止它由引擎决定（`achievements.script.tl:714`，`achievements.script.tl:592`）。

## 脚本检查的成就

| 成就 | 脚本检查什么 | 来源 |
|---|---|---|
| **包裹到达** | 一件货物送达目的地 | `achievements.script.tl:255-259`，`achievements.script.tl:714-718` |
| **以谁之名** | 完成一项补贴 | `achievements.script.tl:275-278`，`achievements.script.tl:720-724` |
| **补贴风潮** | 连续完成 10 项补贴，中间没有失败；补贴失败会把计数重置为 0 | `achievements.script.tl:277-283`，`achievements.script.tl:726-730` |
| **守护者** | 城镇的送货评价变为**极佳** | `achievements.script.tl:304-310`，`towns.script.tl:108-111`，`achievements.script.tl:732-736` |
| **城市发展** | 城镇升级 | `achievements.script.tl:287-289`，`town_growth.script.tl:92` |
| **增加需求** | 城镇产生新的货物类型需求 | `achievements.script.tl:291-293`，`achievements.script.tl:750-754` |
| **不是我的错** | 城镇的声誉**下降**到 **1 %** 以下 | `achievements.script.tl:295-301`，`towns.script.tl:111-114` |
| **升值** | 公司提升一个等级 | `achievements.script.tl:314-316`，`achievements.script.tl:762-766` |
| **职业阶梯** | 公司达到最高等级 | `achievements.script.tl:318-324`，`achievements.script.tl:768-772` |
| **园艺师** | 在一次建造中只放置树木（没有移除任何东西，也不是通过植树造林） | `achievements.script.tl:413-444` |
| **完美主义者** | 同一座车站按顺序被拆除、重建、拆除、重建，中间没有建造或移除其他车站 | `achievements.script.tl:338-384`，`achievements.script.tl:776-792` |
| **集中建设** | 包括总部在内，至少 10 座地标的最近城镇相同 | `achievements.script.tl:355-363`，`achievements.script.tl:386-406`，`achievements.script.tl:449-477`，`achievements.script.tl:795-811` |
| **高峰停靠** | 你的某列列车到站时第一节车厢高于 **500 m** | `achievements.script.tl:489-499`，`achievements.script.tl:813-817` |
| **离岸** | 你的某架直升机到达石油平台的站点 | `achievements.script.tl:502-532`，`achievements.script.tl:819-823` |
| **传承舰队** | 基础游戏的每种船舶型号同时在你的船舶线路上运行 | `achievements.script.tl:825-866` |
| **第三类接触** | 你点击一个 UFO | `achievements.script.tl:883-896` |
| **守时者** | 你手动更改一天中的时间 | `achievements.script.tl:929-934` |

- **完美主义者**只计算增加或移除一整座车站的建造：给车站增加站台或模块不算（`achievements.script.tl:335-336`）。
- **集中建设**在每座地标完工时计数，算入当时离它最近的城镇；被拆除的地标会从计数中移除，总部在升级时会转到新的最近城镇（`achievements.script.tl:466`、`achievements.script.tl:355-363`、`achievements.script.tl:386-406`）。每当某个城镇的计数变化时都会检查，因此已有 10 座或以上的城镇也会解锁（`achievements.script.tl:806`）。
- **传承舰队**只在一种从未停过站的船舶型号到站时检查；它看的是你船舶线路上的载具，而不是车库里的船（`achievements.script.tl:826`，`achievements.script.tl:840-856`）。
- **不是我的错**需要的是声誉，而不是其他评价：见[城镇声誉](reputation.html)。

```tip scripts
高峰停靠检查的是列车停下时第一节车厢的高度，而不是站房的高度。把车站建在 500 m 以上的山上，并让一列列车开到那里。
```

## 跨游戏计数器

这些计数会在各局游戏之间延续（由平台保存）。脚本只发送自上次检查以来的变化。

| 计数器 | 成就 | 计入什么 | 来源 |
|---|---|---|---|
| 轨道长度 | **环球建造者** | 日志总长度（km）的增长；移除时不会扣除 | `achievements.script.tl:593-605` |
| 人口 | **全球人口** | 地图人口相对于载入游戏时人口的增长 | `achievements.script.tl:594`，`achievements.script.tl:607-615` |
| 乘客 | **客运先锋** | 在你的线路上完成行程的乘客 | `achievements.script.tl:270-272`，`achievements.script.tl:617-623` |
| 货物 | **货运先锋** | 送达的货物 | `achievements.script.tl:625-631` |
| 气候 | **大亨中的大亨** | 公司在该地图达到最高等级时的地图气候 | `achievements.script.tl:633-649` |
| 收入 | **邪恶财富** | 你的收入累计，以十亿计 | `achievements.script.tl:236-238`，`achievements.script.tl:651-672` |
| 货物类型 | **销售大师** | 基础游戏的每种货物类型各送达一次 | `achievements.script.tl:20-22`，`achievements.script.tl:230-232`，`achievements.script.tl:674-689` |
| 载具 | **鉴赏家** | 基础游戏的每种载具型号各到站一次 | `achievements.script.tl:16-18`，`achievements.script.tl:469-481`，`achievements.script.tl:691-707` |
| 动物 | **动物爱好者** | 基础游戏的每种动物各点击一次 | `achievements.script.tl:24-26`，`achievements.script.tl:809-834` |

- 模组中的载具、货物和动物永远不计入这些计数器：只采用基础游戏的文件（`::/vehicle`，`::/cargos`，`::/animal`）（`achievements.script.tl:16-26`）。
- 对于鉴赏家，载具必须**到达线路的站点**；只购买是不够的。

```engine
成就是否仍可解锁（isAchievementUnlockable）、计数器是否被关闭（areStatsDisabled）、各计数器的目标，以及脚本中没有的 24 个成就，都由引擎和平台处理。官方 wiki 称，使用非外观类模组或游戏设置偏离标准值时，通常无法获得成就。
```

## 模组与成就

使用模组本身**不会**关闭成就。决定因素有两个：每个已启用的模组是否被标记为 **cosmetic**（外观类），以及游戏设置是否保持标准值。

- 每个模组的 `mod.json` 中都有 `cosmetic` 标志。游戏自带的 API 文档（文件夹 `api/tealdef`，字段 `ModDesc.cosmetic`）写道："If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing"（如果模组纯属外观类，使用外观类模组时仍可在游戏中获得成就）。
- 官方 DLC 和战役任务也是模组，而且全部被标记为外观类（`dlcs/*/mod.json`、`mods/release/urbangames_campaign*/mod.json`）。
- 在新游戏页面和读取游戏页面，游戏会检查已启用模组的列表是否仍允许获得成就（`new_game_or_map_settings_page.tl:907-912`、`savegame_react_util.tl:1201-1203`）。如果不允许，难度旁会出现黄色标签，显示 **"Achievements cannot be earned (…)."**（无法获得成就），括号内是原因：**added mods**（添加了模组）、**created with mods**（使用模组创建，即下面的标志）或 **foreign savegame**（其他用户的存档）（`savegame_react_util.tl:923-969`）。
- 每个存档也有自己的标志（`achievementsEarnable`）。如果它是关闭的，无论你现在选择哪些模组，读取页面也会显示这个黄色标签（`savegame_react_util.tl:934-935`）。只有强制重新开启成就的模组才会被再次检查（`savegame_react_util.tl:938-939`）。
- 游戏设置（难度和其他游戏参数）是第二个原因：数值偏离标准值时，难度会显示为 **"Custom"**（自定义）（`difficulty_util.tl:201-229`），而根据官方 wiki，此时无法获得成就。

所以，只使用外观类模组且设置为标准值的游戏仍然可以获得成就。只要有一个非外观类模组，或设置偏离标准值，就足以阻止成就；而存档一旦被阻止，就会一直被阻止。

```engine
具体哪些设置算作"偏离标准值"，以及存档标志在何时被设置，由引擎决定，不在可读的文件中。
```

```tip scripts
游戏本身的规则很明确：只有所有人都按同样的规则玩，成就才有意义；否则还有什么意思？靠钻规则空子拿到的成就，算不上真正的成就。只要启用了任何非外观类模组，脚本就会阻止成就；存档一旦被阻止，就会一直被阻止。你不需要逐个检查模组：难度旁出现黄色标签，成就就是关闭的；没有出现，成就就算数。推荐玩法：在标准设置、只用外观类模组的游戏中获得成就，把玩法类模组和自定义设置留给单独的自由模式或沙盒游戏。
```

## 小贴士

- 每个“首次”成就都与上一次检查相比较：需要在该成就仍未解锁的游戏中发生**新的**事件，存档中旧的补贴或等级不会再次计入（`achievements.script.tl:715`，`achievements.script.tl:869`）。
- 你的等级、补贴和声誉分别在[公司等级、特权与总部](company.html)、[补贴](subsidies.html)和[城镇声誉](reputation.html)中说明。

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 脚本中有 17 个成就和 9 个计数器。它细化了官方说明：守护者指送货评价达到极佳，不是我的错指声誉低于 1 %，高峰停靠指第一节车厢高于 500 m，完美主义者指同一车站拆除-重建-拆除-重建，传承舰队指基础游戏的所有船舶型号同时在线路上。计数器只计入基础游戏的载具、货物和动物。
result: refines
```
