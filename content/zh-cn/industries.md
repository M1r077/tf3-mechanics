---
title: 产业
summary: 生产规则、库存、地块与扩张、产业为什么不扩张或没有加成、闲置产业何时关闭，以及新产业如何出现。
domain: industries
official: gamemanual:simulation:industriescargos
status: verified
updated: 2026-12-17
game: 40464
fact: 5 年 | 没有装载也没有消耗，产业就成为关闭候选
fact: 1.1 % | 极少（默认）时每年的概率，之后 730 天倒计时
fact: +50–150 % | 加成货物的加成，每个产业固定
fact: 3 个月 | 每批加成货物的加成时长
fact: ×2/3 – ×1.5 | 产业目标密度：新产业无法关闭
---

每个产业都按**规则**运转：“从输入库存取这个，放那个进输出库存”，每年固定次数。原料产业（矿场、农场、油井）不需要输入，规模来自**地块**。有两种加成能让产量翻倍：**加成货物**（仅原料产业）和**工人**。

## 生产规则

- 规则给出每轮使用和产出的货物，以及每年的轮数：一轮持续一年 ÷ 该数，生产规则会因加成而缩短（`industry_react_util.tl:51-57`）。产业窗口的“生产”部分用小数字显示。
- 窗口中的**最大**数值是：每轮 × 每年轮数 × 规模系数（`rule.consumptionFactor`）× 加成 × 设置**工业生产力**，后两项仅用于生产规则（`industry_util.tl:310-379`、`industry_util.tl:357-362`）。
- **工业生产力**：50 %、75 %、100 %、150 % 或 200 %。预设：简单 150 %，正常 100 %，困难 75 %，极难 50 %（`difficulty_util.tl:41`、`difficulty_util.tl:93`、`difficulty_util.tl:120`、`difficulty_util.tl:148`、`difficulty_util.tl:175`、`mod.script.tl:211-212`）。
- 例如铁厂：6 铁矿石 + 6 煤炭 → 3 钢 + 4 金属薄板，每年 121.7 轮：730 铁矿石和 730 煤炭 → 365 钢和 487 金属薄板（`steel_mill.con.lua:46-74`）。缺一种输入，规则就停。
- 罐头工厂有两条规则：鱼 + 金属薄板，或肉类 + 金属薄板（`food_factory.con.lua:46-77`）。

```engine
规则由引擎执行。引擎可能延长一轮，这时提示显示“（因运输时间 + …）”（`industry_react_util.tl:61-76`）。何时、延长多少不在脚本里，所以实际产量可能低于最大值。
```

## 库存

- 每种货物有自己的库存和上限：例如煤矿存 100 工具和 400 煤炭，铁厂存 800 铁矿石、800 煤炭、400 钢和 500 金属薄板（`coal_mine.con.lua:47-70`、`steel_mill.con.lua:46-74`）。
- 库存永不损耗（`industryutil.lua:40-44`）：货物可以一直等。
- 输出库存满了不会停产：多出的货物被丢弃（官方 wiki）。**货流量**图表显示**已消耗**、**已生产**和**已摧毁**（`industry_eow.script.tl:807-819`）。
- 建造参数**输入**设为关闭时，规则失去输入，产业也没有输入库存（`industryutil.lua:321-329`、`industryutil.lua:425-429`、`industryutil.lua:474-484`）。

## 地块与扩张

- 原料产业和牲畜养殖场有**地块**（田地、矿井、钻塔）。等级就是地块数（`industryutil.lua:647-662`）。
- 规则随地块增长：每轮产出 × 地块数 ÷ **该类产业的全部地块数**，四舍五入，至少 1。输入按同样比例减少，向上取整，至少 1；但只要有一项产出保持全额（例如产出 1，无法再低），输入就完全不减；增产规则从不减少（`industryutil.lua:267-301`）。有 8 种地块的煤矿，若只有 4 块，每轮产 8 煤炭而不是 16。
- 每个产业有一个上限：在一半地块到全部之间随机，或用参数**产业规模**选小 / 中 / 大（50 / 75 / 100 %）（`industryutil.lua:564-582`）。上限为 8 中 5 的矿场永远达不到完整规则。
- 选“中”时，如果 75 % 向上取整等于全部地块，上限就是全部地块减一（`industryutil.lua:568-571`）。新产业以放置时引擎建好的地块开始，等级由这些地块决定（`industryutil.lua:647-662`）。
- 每过半年**游戏时间**，游戏可能增加**一个地块**（`industries_config.res.lua:5`、`industries.script.tl:308-314`）。用的是标准年的一半，所以日历速度不改变频率（见[游戏时间与日历](time.html)）。
- 概率为（评分 − 25 %）÷ 50 %，评分 = 生产评分 × 你运走的产量比例（最多 1）：25 % 及以下从不，75 % 及以上必定（`industries.script.tl:315-326`）。
- 所以你不运走货物的产业**永远不会扩张**。工厂没有地块，也不会扩张。
- 到上限时窗口显示**产业已发展至最大规模。**；被建筑、轨道或道路挡住时显示**产业无法继续扩张。**（`industry_react_util.tl:588-602`、`industries.script.tl:69-94`）。没有脚本会移除地块；官方 wiki 说被拆除的地块会降低产量。
- 游戏脚本跳过你拥有的产业、手动发展的产业和正在关闭倒计时的产业：它们不会从脚本得到地块（`industries.script.tl:252-257`、`industries.script.tl:291-307`）。
- 每种产业从 1940 年起有新外观（石油平台从 1950 年起）。到了那一年，成长抽签成功时会以新外观重建，而不是增加地块(`industries.script.tl:16-34`, `industries.script.tl:328-338`)。在那一年之前，它保留旧道路，石油平台也没有直升机停靠点(`industryutil.lua:49-62`, `industryutil.lua:163-166`)。

例如**伐木营地**：20 个地块，每轮 8 木材，每年 30.4 轮（`forest.con.lua:57-69`、`forest.con.lua:78-101`）。每轮产出 8 × 地块数 ÷ 20，四舍五入，至少 1（`industryutil.lua:273-283`）：

| 地块（等级） | 每轮木材 | 每年木材（最大，无加成，生产力 100 %） |
|---|---|---|
| 1–3 | 1 | 30 |
| 4–6 | 2 | 61 |
| 7–8 | 3 | 91 |
| 9–11 | 4 | 122 |
| 12–13 | 5 | 152 |
| 14–16 | 6 | 183 |
| 17–18 | 7 | 213 |
| 19–20 | 8 | 243 |

产量是阶梯式增长的：新地块不一定提高产量。

## 为什么我的产业不扩张？

```diagram ind_growth
```

1. **货物没运走**：评分统计的是装上你车辆的产量比例。生产评分为 100 % 时，运走 25 % 及以下没有机会，50 % 概率一半，75 % 及以上每半年一个地块。
2. **已到上限**：**产业已发展至最大规模。** 上限在建造时抽取（一半到全部地块），永不改变。
3. **被挡住**：**产业无法继续扩张。** 移除下一个地块位置（窗口中显示）上的道路、轨道或建筑。
4. **不是原料产业**：工厂没有地块。
5. **关闭倒计时**、归你所有或手动发展：脚本不会让它扩张（见上）。
6. **没有产出**：当年什么都没生产的产业会被跳过（`industries.script.tl:315-318`）。

```tip scripts
**想让矿场或农场扩建，就要运走至少 75 % 的产量，并保持较高的生产评价。** 概率按生产评价 × 运走比例计算：25 % 及以下没有新地块；75 % 及以上且生产评价为 100 % 时，每半年一个，直到上限。
```

```engine
生产评分（getProductionRating）、年产量与运走量（getCargoOutputPerYear、getCargoShippedPerYear），以及新地块的位置（makeIndustryExtendProposal）都是引擎的值。
```

## 加成货物

13 种原料产业有第二条规则——**加成**：每年 4 次从输入库存取一批加成货物，运行期间给出加成。

| 产业 | 地块 | 满规模每年产量 | 加成批量（每年 4 批） | 来源 |
|---|---|---|---|---|
| 粘土矿坑 | 8 | 365 粘土 | 12 工具 | `clay_pit.con.lua:45-85` |
| 煤矿 | 8 | 320 煤炭 | 13 工具 | `coal_mine.con.lua:47-88` |
| 棉花农场 | 21 | 274 羊毛 | 17 肥料 | `cotton_farm.con.lua:45-101` |
| 作物农场 | 20 | 274 谷物 + 183 蔬菜 | 17 肥料 | `farm.con.lua:47-109` |
| 渔场 | 18 | 263 鱼 | 12 工具 | `fishing_grounds.con.lua:47-104` |
| 伐木营地 | 20 | 243 木材 | 15 机器 | `forest.con.lua:47-102` |
| 铁矿场 | 8 | 365 铁矿石 | 15 机器 | `iron_ore_mine.con.lua:47-87` |
| 采油平台 | 9 | 365 原油 | 12 机器 | `oil_platform.con.lua:49-100` |
| 油井 | 14 | 548 原油 | 15 机器 | `oil_well.con.lua:47-97` |
| 采石场 | 7 | 365 石料 | 12 工具 | `quarry.con.lua:47-86` |
| 橡胶农场 | 23 | 365 橡胶 | 17 肥料 | `rubber_farm.con.lua:44-105` |
| 挖砂船 | 9 | 365 沙子 | 15 机器 | `sand_excavator.con.lua:47-95` |
| 沙坑 | 8 | 365 沙子 | 12 工具 | `sand_pit.con.lua:47-87` |

- 加成在每个产业抽取一次：**+50 % 到 +150 %**，精确到 1 %（`industryutil.lua:436-447`）。加成部分显示为“+X %”（`industry_util.tl:428-434`）。使用参数**促进因素**时改为 +50 %、+75 %、+100 %、+125 % 或 +150 %（`industryutil.lua:331-341`）。
- 窗口在最后一批持续期间（3 个月），或库存一凑满一批时，就显示加成为生效（`industry_util.tl:55-91`）。
- 批量**不**随地块减少：小矿场和大矿场需要一样多的工具（`industryutil.lua:269-271`）。
- 两种加成相乘：产量 × 工人系数 ×（1 + 加成货物加成）（`industry_util.tl:42-104`）。

## 工人加成

一半的岗位（例如 20 个中的 10 个）必须由最近 2 年内**乘你的客运线路到达**的居民占据（`industry_productivity_util.tl:3`, `industry_productivity_util.tl:35-48`, `industry_productivity_util.tl:74`）。系数在 ×1.5 到 ×2.5 之间随机，每个产业固定；建筑也可以设定自己的系数（`industry_productivity_util.tl:58-72`）。只是被分配的工人不算。详见：[工人与工人加成](workers.html)。

## 为什么我的产业没有加成？

1. **不是原料产业**：工厂没有加成规则，只有工人加成（`steel_mill.con.lua:64-73`）。
2. **批量不足**：库存里要有完整一批，例如煤矿要 13 工具。每年少于 4 批（52 工具），加成会在两次送货之间中断。
3. **货物不对**：按产业不同为工具、机器或肥料（上表）。
4. **工人**：只分配不够；加成部分统计的是到达人数（“12/10”）（`industry_react_util.tl:617-654`）。见 [工人与工人加成](workers.html)。

```tip scripts
**想让加成从不中断，每年至少送 4 批完整的货**（煤矿为 52 件工具）。每批货让加成持续 3 个月。
```

## 闲置产业何时关闭？

```diagram ind_closure
```

每个产业每 100 次更新检查一次（`industries.script.tl:242-243`）：

1. **候选**：**5 年**内没有货物**装载**上车，也没有**消耗**（从未有过则从建成时算起）（`industry_spawn_util.tl:8-34`、`industries_config.res.lua:6`）。只生产不算。
2. **概率**：每次检查时，候选按设置**工业关闭频率**年概率的一部分抽签，一年累计起来就是该概率（下表）（`industries.script.tl:242-243`, `industries.script.tl:264-275`）。
3. **倒计时**：出现通知**工业关闭**，剩 2 年（730 天）（`industries_config.res.lua:7`、`industry_close.script.tl:53-68`）。之后产业连同它自己的道路段一起被移除（`industries.script.tl:291-299`、`industries.script.tl:373-382`、`industry_util.tl:560-601`）。
4. **挽救**：倒计时期间只要有一次装载或消耗就会取消（`industries.script.tl:278-281`）。为它接受**供应产业**或**运输工人**补贴，在补贴期间倒计时被取消（`subvention_util.tl:473-484`、`subvention_util.tl:478-483`）。它不会重置 5 年检测（`industry_spawn_util.tl:21-25`）：如果没有装载或消耗，产业以后仍可能再次被标记。

```tip scripts
**收到工业关闭通知？在 730 天内装载或交付一次就能取消。** 为这个产业接受供应产业或运输工人补贴，在补贴期间会取消，但要继续装载：5 年检测不会重置。
```

| 工业关闭频率 | 作为候选每年的概率 | 一半候选被标记所需时间 | 预设 | 来源 |
|---|---|---|---|---|
| 从不 | 0 | 从不 | 简单 | `difficulty_util.tl:94` |
| 极少（默认） | 1.1 % | 约 63 年 | 正常 | `difficulty_util.tl:121` |
| 有时 | 2.2 % | 约 32 年 | 困难 | `difficulty_util.tl:149` |
| 经常 | 4.4 % | 约 16 年 | – | `difficulty_util.tl:37` |
| 极频繁 | 8.8 % | 约 8 年 | 极难 | `difficulty_util.tl:176` |

概率为每年 0.011 × 0、1、2、4 或 8（`mod.script.tl:184`、`mod.script.tl:217-218`、`difficulty_util.tl:37`）。你拥有的产业永不关闭，手动发展的产业也不会；关闭暂停期间（基础游戏中只在教程期间）不会开始关闭，进行中的倒计时会被取消（`industries.script.tl:252-260`, `mission_sim.script.tl:825`, `mission_sim.script.tl:861`）。

```engine
什么算“装载”和“消耗”（日志 itemsLoaded 和 itemsConsumed，例如加成货物算不算）、manualDevelopment 标志，以及有车库的产业为何被跳过（`industries.script.tl:284-290`），都在引擎一侧。引擎如何处理失去输入的加成规则（输入关闭）也是如此。
```

## 新产业

新产业由游戏脚本请求、引擎放置。通知为 **New Industry Founded**："A visionary entrepreneur smells an opportunity for profit and has founded {industry}."(`industry_spawn.script.tl:19-21`)；类型名为 **Industry Founded**(`industry_spawn.res.lua:6`)。

- **每半个标准年**，脚本请求一个新产业；新产业关闭时（地图编辑器）不请求(`industries_config.res.lua:8`, `industries.script.tl:129-137`, `industries.script.tl:347-351`)。
- **哪种类型**：引擎给出每种类型的目标数。脚本把它向你实际使用的该类型数量（过去 5 年内有装载或消耗，按规模计）靠拢一半，并保留低于该数的类型，缺得最多的优先(`industries_config.res.lua:10`, `industry_spawn_util.tl:82-90`, `industry_spawn_util.tl:124-164`)。城镇或地标需要的类型优先，地图上没有的必需类型最先(`industry_spawn_util.tl:229-272`)。
- **新需求**：每 3 个标准日，脚本比较城镇和地标的需求。每次变化会再排入 5 个请求，每 3 天一个，只创立地图上缺少的必需类型(`industries_config.res.lua:9`, `industries.script.tl:143-191`)。
- **关闭之后**，同一类型在半年到一年内不能创立(`industry_spawn_util.tl:3-4`, `industry_spawn_util.tl:92-111`, `industries.script.tl:300-304`)。
- 如果没有缺少的类型，就不会创立；位置由引擎选择(`industry_spawn_util.tl:283-285`, `industries.script.tl:124`)。

脚本交给引擎的值（`mod.script.tl:140-145`、`mod.script.tl:179-181`、`mod.script.tl:209-210`）：

| 配置项 | 值 | 含义 |
|---|---|---|
| spawnTargetTimeSpan | 50 × 365.25 标准天 | 名为“目标时间”：游戏时间 50 个标准年 |
| spawnProbabilityExponent | 3.0 | 生成概率的指数（公式在引擎中） |
| spawnIndustries | 地图编辑器中关闭，游戏中开启 | 地图编辑器中没有新产业 |
| industryDensity | 1 × **产业目标密度** | 产业的目标数量 |
| maxNumberPerArea, absoluteMinimum | 每 km² 0.8（主机 0.64），24 | 每面积上限和最小数量（用法在引擎端） |

**产业目标密度**（“设置地图上的产业目标密度”）：5 档，×2/3、×5/6、×1、×1.2、×1.5（`difficulty_util.tl:55`、`difficulty_util.tl:85`）。

- 它在高级设置的经济部分（`advanced_settings.tl:287-291`），不属于简单 … 极难预设（`difficulty_util.tl:90-199`）。
- 在新游戏菜单中，**产业密度**（开局时的产业，同样 5 个系数）会把**产业目标密度**设为同一档（`new_game_or_map_settings_page.tl:159-166`、`new_game_react_util.tl:288-296`）。想让两者不同，之后在高级设置中修改目标。
- **没有设置能关闭它**：最低一档是 ×2/3。只有地图编辑器没有新产业。模组可以做到。
- 速度：目标时间以标准天计，和所有游戏时间规则一样，所以日历速度和暂停日历应该不会减慢它。日历暂停时实测：在 1809 秒游戏时间内出现了 3 个新产业，间隔 760 秒和 728 秒，所以暂停日历不会阻止新产业。用 [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) 在 3 局游戏中实测（约 500 个新产业）：在所有日历速度（×4、×1、×0.5、×0.25）下，新产业约每 **730 秒**游戏时间出现一个。×0.25 时约为 45 天，×4 时约为 2 年。 这些测量来自 40444，当时还不是脚本负责；730 秒接近半个标准年（每天 4 秒为 720 秒），即新的间隔（推断）。
- 资源勘探（见下）使用同一个引擎调用并带上城镇，所以引擎中存在“城镇附近”的生成（`company.script.tl:203`）。教程也用它（`tutorial_init.tl:23-24`）。

```engine
引擎如何设定每种类型的目标数（Industry Target Density、地图面积、城镇）、新产业放在哪里，以及 50 年目标时间和指数 3 是否仍在使用，都在引擎中。没有脚本解释为什么同一类型的多个产业会挨在一起出现（“九座煤矿挨在一起”）。
```

### 资源勘探

公司特权**资源勘探**在你选的城镇附近寻找该资源的新产业：每月尝试一次，概率从 20 % 升到 60 %，持续 6 个月（`company_util.tl:14-17`、`company.script.tl:300-308`、`company.script.tl:131-143`）。如果该资源有多种产业类型，按随机顺序尝试（`company.script.tl:186-207`）。全部失败则返还许可（`company.script.tl:107-111`）。

## 须知

- 想让原料产业扩张，就要从它那里运货：没运走的产量会阻止扩张，无论有多少加成。
- 把加成货物送到最大的矿场和农场：批量一样，加成随地块增加。
- 库存不会损耗：可以提前送加成货物，直到库存上限（100）。
- 加成会增加噪音和污染：煤矿的污染一个加成从 10 升到 15，两个升到 20（`coal_mine.con.lua:99-117`）。
- 想要更少的新产业：在高级设置中把**产业目标密度**设为最低一档；无法设为零。
- 默认设置下闲置产业很少关闭；在极频繁时，偶尔装点货。

```check
official: "No goods have been consumed/produced in the last 10 years. No goods have been shipped from this industry in the last 10 years. [...] For abandoned industries there is a countdown of 730 days before the industry is effectively closed." ([Industries and Cargo](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:industriescargos))
scripts: 是 5 年而不是 10 年，且生产不算：只算装载上车或被消耗的货物。5 年后产业只是候选：每年以 1.1 %（极少）到 8.8 %（极频繁）的概率被标记。倒计时如所述为 730 天。加成货物每个产业 +50 % 到 +150 %，每批持续 3 个月。新产业：没有开关设置，只有产业目标密度 ×2/3 到 ×1.5；地图编辑器中没有。
result: differs
```
