---
title: 產業
summary: 生產規則、庫存、用地與擴展、產業為什麼不擴展或沒有加速效果、閒置產業何時關閉，以及新產業如何出現。
domain: industries
official: gamemanual:simulation:industriescargos
status: verified
updated: 2026-12-17
game: 40464
fact: 5 年 | 沒有裝載也沒有消耗，產業就成為關閉候選
fact: 1.1 % | 極少（預設）時每年的機率，之後 730 天倒數
fact: +50–150 % | 加速貨物的加成，每個產業固定
fact: 3 個月 | 每批加速貨物的加成時間
fact: ×2/3 – ×1.5 | 產業密度目標：新產業無法關閉
---

每個產業都依**規則**運作：「從投入庫存取這個，把那個放進產出庫存」，每年固定次數。原料產業（礦場、農場、油井）不需要投入，規模來自**用地**。有兩種加速能讓產量倍增：**加速貨物**（僅原料產業）和**工人**。

## 生產規則

- 規則給出每輪使用和產出的貨物，以及每年的輪數：一輪持續一年 ÷ 該數，生產規則會因加速而縮短（`industry_react_util.tl:51-57`）。產業視窗的「生產」部分以小數字顯示。
- 視窗中的**上限**數值是：每輪 × 每年輪數 × 規模係數（`rule.consumptionFactor`）× 加速 × 設定**產業產能**，後兩項僅用於生產規則（`industry_util.tl:310-379`、`industry_util.tl:357-362`）。
- **產業產能**：50 %、75 %、100 %、150 % 或 200 %。預設組合：簡單 150 %，普通 100 %，困難 75 %，極度困難 50 %（`difficulty_util.tl:41`、`difficulty_util.tl:93`、`difficulty_util.tl:120`、`difficulty_util.tl:148`、`difficulty_util.tl:175`、`mod.script.tl:211-212`）。
- 例如煉鋼廠：6 鐵礦 + 6 煤 → 3 鋼 + 4 板金屬，每年 121.7 輪：730 鐵礦和 730 煤 → 365 鋼和 487 板金屬（`steel_mill.con.lua:46-74`）。缺一種投入，規則就停。
- 罐頭工廠有兩條規則：漁獲 + 板金屬，或肉品 + 板金屬（`food_factory.con.lua:46-77`）。

```engine
規則由引擎執行。引擎可能延長一輪，這時提示顯示「（+…，因配送時間影響）」（`industry_react_util.tl:61-76`）。何時、延長多少不在腳本裡，所以實際產量可能低於上限。
```

## 庫存

- 每種貨物有自己的庫存和上限：例如煤礦場存 100 工具和 400 煤，煉鋼廠存 800 鐵礦、800 煤、400 鋼和 500 板金屬（`coal_mine.con.lua:47-70`、`steel_mill.con.lua:46-74`）。
- 庫存永不損耗（`industryutil.lua:40-44`）：貨物可以一直等。
- 產出庫存滿了不會停產：多出的貨物被丟棄（官方 wiki）。**貨物流動**圖表顯示**已消耗**、**已生產**和**已銷毀**（`industry_eow.script.tl:807-819`）。
- 建造參數**投入**設為關閉時，規則失去投入，產業也沒有投入庫存（`industryutil.lua:321-329`、`industryutil.lua:425-429`、`industryutil.lua:474-484`）。

## 用地與擴展

- 原料產業和畜牧農場有**用地**（田地、礦井、鑽塔）。等級就是用地數（`industryutil.lua:647-662`）。
- 規則隨用地成長：每輪產出 × 用地數 ÷ **該類產業的全部用地數**，四捨五入，至少 1。投入按同樣比例減少，無條件進位，至少 1；但只要有一項產出維持全額（例如產出 1，無法再低），投入就完全不減；增產規則從不減少（`industryutil.lua:267-301`）。有 8 種用地的煤礦場，若只有 4 塊，每輪產 8 煤而不是 16。
- 每個產業有一個上限：在一半用地到全部之間隨機，或用參數**產業規模**選小 / 中 / 大（50 / 75 / 100 %）（`industryutil.lua:564-582`）。上限為 8 中 5 的礦場永遠達不到完整規則。
- 選「中」時，如果 75 % 無條件進位後等於全部用地，上限就是全部用地減一（`industryutil.lua:568-571`）。新產業以放置時引擎建好的用地開始，等級由這些用地決定（`industryutil.lua:647-662`）。
- 每過半年**遊戲時間**，遊戲可能增加**一塊用地**（`industries_config.res.lua:5`、`industries.script.tl:308-314`）。用的是標準年的一半，所以月曆速度不改變頻率（見[遊戲時間與月曆](time.html)）。
- 機率為（評分 − 25 %）÷ 50 %，評分 = 生產評分 × 你運走的產量比例（最多 1）：25 % 以下從不，75 % 以上必定（`industries.script.tl:315-326`）。
- 所以你不運走貨物的產業**永遠不會擴展**。工廠沒有用地，也不會擴展。
- 到上限時視窗顯示**產業規模已擴展至極限。**；被建築、軌道或道路擋住時顯示**產業受限，無法進一步擴展。**（`industry_react_util.tl:588-602`、`industries.script.tl:69-94`）。沒有腳本會移除用地；官方 wiki 說被拆除的用地會降低產量。
- 遊戲腳本會跳過你擁有的產業、手動發展的產業和正在關閉倒數的產業：它們不會從腳本得到用地（`industries.script.tl:252-257`、`industries.script.tl:291-307`）。
- 每種產業從 1940 年起有新外觀（石油平台從 1950 年起）。到了那一年，成長抽籤成功時會以新外觀重建，而不是增加地塊(`industries.script.tl:16-34`, `industries.script.tl:328-338`)。在那一年之前，它保留舊道路，石油平台也沒有直升機停靠點(`industryutil.lua:49-62`, `industryutil.lua:163-166`)。

例如**伐木營地**：20 塊用地，每輪 8 原木，每年 30.4 輪（`forest.con.lua:57-69`、`forest.con.lua:78-101`）。每輪產出 8 × 用地數 ÷ 20，四捨五入，至少 1（`industryutil.lua:273-283`）：

| 用地（等級） | 每輪原木 | 每年原木（上限，無加速，產能 100 %） |
|---|---|---|
| 1–3 | 1 | 30 |
| 4–6 | 2 | 61 |
| 7–8 | 3 | 91 |
| 9–11 | 4 | 122 |
| 12–13 | 5 | 152 |
| 14–16 | 6 | 183 |
| 17–18 | 7 | 213 |
| 19–20 | 8 | 243 |

產量是階梯式成長的：新用地不一定提高產量。

## 為什麼我的產業不擴展？

```diagram ind_growth
```

1. **貨物沒運走**：評分統計的是裝上你車輛的產量比例。生產評分為 100 % 時，運走 25 % 以下沒有機會，50 % 機率一半，75 % 以上每半年一塊用地。
2. **已到上限**：**產業規模已擴展至極限。** 上限在建造時抽取（一半到全部用地），永不改變。
3. **被擋住**：**產業受限，無法進一步擴展。** 移除下一塊用地位置（視窗中顯示）上的道路、軌道或建築。
4. **不是原料產業**：工廠沒有用地。
5. **關閉倒數**、歸你所有或手動發展：腳本不會讓它擴展（見上）。
6. **沒有產出**：當年什麼都沒生產的產業會被跳過（`industries.script.tl:315-318`）。

```tip scripts
**想讓礦場或農場擴建，就要運走至少 75 % 的產量，並保持較高的生產評價。** 機率按生產評價 × 運走比例計算：25 % 以下沒有新用地；75 % 以上且生產評價為 100 % 時，每半年一塊，直到上限。
```

```engine
生產評分（getProductionRating）、年產量與運走量（getCargoOutputPerYear、getCargoShippedPerYear），以及新用地的位置（makeIndustryExtendProposal）都是引擎的值。
```

## 加速貨物

13 種原料產業有第二條規則——**加速**：每年 4 次從投入庫存取一批加速貨物，運作期間給予加成。

| 產業 | 用地 | 滿規模每年產量 | 加速批量（每年 4 批） | 來源 |
|---|---|---|---|---|
| 陶土礦坑 | 8 | 365 陶土 | 12 工具 | `clay_pit.con.lua:45-85` |
| 煤礦場 | 8 | 320 煤 | 13 工具 | `coal_mine.con.lua:47-88` |
| 棉花農場 | 21 | 274 羊毛 | 17 肥料 | `cotton_farm.con.lua:45-101` |
| 作物農場 | 20 | 274 穀物 + 183 蔬菜 | 17 肥料 | `farm.con.lua:47-109` |
| 漁場 | 18 | 263 漁獲 | 12 工具 | `fishing_grounds.con.lua:47-104` |
| 伐木營地 | 20 | 243 原木 | 15 機械 | `forest.con.lua:47-102` |
| 鐵礦場 | 8 | 365 鐵礦 | 15 機械 | `iron_ore_mine.con.lua:47-87` |
| 鑽油平台 | 9 | 365 原油 | 12 機械 | `oil_platform.con.lua:49-100` |
| 油井 | 14 | 548 原油 | 15 機械 | `oil_well.con.lua:47-97` |
| 採石場 | 7 | 365 石材 | 12 工具 | `quarry.con.lua:47-86` |
| 橡膠農場 | 23 | 365 橡膠 | 17 肥料 | `rubber_farm.con.lua:44-105` |
| 抽砂設施 | 9 | 365 沙子 | 15 機械 | `sand_excavator.con.lua:47-95` |
| 採砂場 | 8 | 365 沙子 | 12 工具 | `sand_pit.con.lua:47-87` |

- 加成在每個產業抽取一次：**+50 % 到 +150 %**，精確到 1 %（`industryutil.lua:436-447`）。加速效果部分顯示為「+X %」（`industry_util.tl:428-434`）。使用參數**加速係數**時改為 +50 %、+75 %、+100 %、+125 % 或 +150 %（`industryutil.lua:331-341`）。
- 視窗在最後一批持續期間（3 個月），或庫存一湊滿一批時，就顯示加速為生效（`industry_util.tl:55-91`）。
- 批量**不**隨用地減少：小礦場和大礦場需要一樣多的工具（`industryutil.lua:269-271`）。
- 兩種加速相乘：產量 × 工人係數 ×（1 + 加速貨物加成）（`industry_util.tl:42-104`）。

## 工人加速效果

一半的職位（例如 20 個中的 10 個）必須由最近 2 年內**搭你的客運路線到達**的居民占據（`industry_productivity_util.tl:3`, `industry_productivity_util.tl:35-48`, `industry_productivity_util.tl:74`）。係數在 ×1.5 到 ×2.5 之間隨機，每個產業固定；建築也可以設定自己的係數（`industry_productivity_util.tl:58-72`）。只是被分配的工人不算。詳見：[工人與工人加速效果](workers.html)。

## 為什麼我的產業沒有加速效果？

1. **不是原料產業**：工廠沒有加速規則，只有工人加速（`steel_mill.con.lua:64-73`）。
2. **批量不足**：庫存裡要有完整一批，例如煤礦場要 13 工具。每年少於 4 批（52 工具），加速會在兩次送貨之間中斷。
3. **貨物不對**：依產業不同為工具、機械或肥料（上表）。
4. **工人**：只分配不夠；加速效果部分統計的是到達人數（「12/10」）（`industry_react_util.tl:617-654`）。見 [工人與工人加速效果](workers.html)。

```tip scripts
**想讓加成從不中斷，每年至少送 4 批完整的貨**（煤礦為 52 件工具）。每批貨讓加成持續 3 個月。
```

## 閒置產業何時關閉？

```diagram ind_closure
```

每個產業每 100 次更新檢查一次（`industries.script.tl:242-243`）：

1. **候選**：**5 年**內沒有貨物**裝載**上車，也沒有**消耗**（從未有過則從建成時算起）（`industry_spawn_util.tl:8-34`、`industries_config.res.lua:6`）。只生產不算。
2. **機率**：每次檢查時，候選依設定**工業關閉頻率**年機率的一部分抽籤，一年累計起來就是該機率（下表）（`industries.script.tl:242-243`, `industries.script.tl:264-275`）。
3. **倒數**：出現通知**工業關閉**，剩 2 年（730 天）（`industries_config.res.lua:7`、`industry_close.script.tl:53-68`）。之後產業連同它自己的道路段一起被移除（`industries.script.tl:291-299`、`industries.script.tl:373-382`、`industry_util.tl:560-601`）。
4. **挽救**：倒數期間只要有一次裝載或消耗就會取消（`industries.script.tl:278-281`）。為它接受**供應產業**或**運送工人**補助，在補助期間倒數被取消（`subvention_util.tl:473-484`、`subvention_util.tl:478-483`）。它不會重設 5 年檢測（`industry_spawn_util.tl:21-25`）：如果沒有裝載或消耗，產業之後仍可能再次被標記。

```tip scripts
**收到工業關閉通知？在 730 天內裝載或配送一次就能取消。** 為這個產業接受供應產業或運送工人補助，在補助期間會取消，但要繼續裝載：5 年檢測不會重設。
```

| 工業關閉頻率 | 作為候選每年的機率 | 一半候選被標記所需時間 | 預設組合 | 來源 |
|---|---|---|---|---|
| 永不 | 0 | 永不 | 簡單 | `difficulty_util.tl:94` |
| 極少（預設） | 1.1 % | 約 63 年 | 普通 | `difficulty_util.tl:121` |
| 偶爾 | 2.2 % | 約 32 年 | 困難 | `difficulty_util.tl:149` |
| 經常 | 4.4 % | 約 16 年 | – | `difficulty_util.tl:37` |
| 頻繁 | 8.8 % | 約 8 年 | 極度困難 | `difficulty_util.tl:176` |

機率為每年 0.011 × 0、1、2、4 或 8（`mod.script.tl:184`、`mod.script.tl:217-218`、`difficulty_util.tl:37`）。你擁有的產業永不關閉，手動發展的產業也不會；關閉暫停期間（基礎遊戲中只在教學期間）不會開始關閉，進行中的倒數會被取消（`industries.script.tl:252-260`, `mission_sim.script.tl:825`, `mission_sim.script.tl:861`）。

```engine
什麼算「裝載」和「消耗」（日誌 itemsLoaded 和 itemsConsumed，例如加速貨物算不算）、manualDevelopment 旗標，以及有車庫的產業為何被跳過（`industries.script.tl:284-290`），都在引擎一側。引擎如何處理失去投入的加速規則（投入關閉）也是如此。
```

## 新產業

新產業由遊戲腳本請求、引擎放置。通知為 **New Industry Founded**："A visionary entrepreneur smells an opportunity for profit and has founded {industry}."(`industry_spawn.script.tl:19-21`)；類型名稱為 **Industry Founded**(`industry_spawn.res.lua:6`)。

- **每半個標準年**，腳本請求一個新產業；新產業關閉時（地圖編輯器）不請求(`industries_config.res.lua:8`, `industries.script.tl:129-137`, `industries.script.tl:347-351`)。
- **哪種類型**：引擎給出每種類型的目標數。腳本把它向你實際使用的該類型數量（過去 5 年內有裝載或消耗，依規模計）靠攏一半，並保留低於該數的類型，缺得最多的優先(`industries_config.res.lua:10`, `industry_spawn_util.tl:82-90`, `industry_spawn_util.tl:124-164`)。城鎮或地標需要的類型優先，地圖上沒有的必需類型最先(`industry_spawn_util.tl:229-272`)。
- **新需求**：每 3 個標準日，腳本比較城鎮與地標的需求。每次變化會再排入 5 個請求，每 3 天一個，只建立地圖上缺少的必需類型(`industries_config.res.lua:9`, `industries.script.tl:143-191`)。
- **關閉之後**，同一類型在半年到一年內不能建立(`industry_spawn_util.tl:3-4`, `industry_spawn_util.tl:92-111`, `industries.script.tl:300-304`)。
- 如果沒有缺少的類型，就不會建立；位置由引擎選擇(`industry_spawn_util.tl:283-285`, `industries.script.tl:124`)。

腳本交給引擎的值（`mod.script.tl:140-145`、`mod.script.tl:179-181`、`mod.script.tl:209-210`）：

| 設定項 | 值 | 意義 |
|---|---|---|
| spawnTargetTimeSpan | 50 × 365.25 標準天 | 名為「目標時間」：遊戲時間 50 個標準年 |
| spawnProbabilityExponent | 3.0 | 產生機率的指數（公式在引擎中） |
| spawnIndustries | 地圖編輯器中關閉，遊戲中開啟 | 地圖編輯器中沒有新產業 |
| industryDensity | 1 × **產業密度目標** | 產業的目標數量 |
| maxNumberPerArea, absoluteMinimum | 每 km² 0.8（主機 0.64），24 | 每面積上限和最小數量（用法在引擎端） |

**產業密度目標**（「設定地圖上的產業密度目標。」）：5 段，×2/3、×5/6、×1、×1.2、×1.5（`difficulty_util.tl:55`、`difficulty_util.tl:85`）。

- 它在進階設定的經濟部分（`advanced_settings.tl:287-291`），不屬於簡單 … 極度困難預設組合（`difficulty_util.tl:90-199`）。
- 在新遊戲選單中，**產業密度**（開局時的產業，同樣 5 個係數）會把**產業密度目標**設為同一段（`new_game_or_map_settings_page.tl:159-166`、`new_game_react_util.tl:288-296`）。想讓兩者不同，之後在進階設定中修改目標。
- **沒有設定能關閉它**：最低一段是 ×2/3。只有地圖編輯器沒有新產業。模組可以做到。
- 速度：目標時間以標準天計，和所有遊戲時間規則一樣，所以月曆速度和暫停月曆應該不會減慢它。月曆暫停時實測：在 1809 秒遊戲時間內出現了 3 個新產業，間隔 760 秒與 728 秒，所以暫停月曆不會阻止新產業。用 [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) 在 3 局遊戲中實測（約 500 個新產業）：在所有月曆速度（×4、×1、×0.5、×0.25）下，新產業約每 **730 秒**遊戲時間出現一個。×0.25 時約為 45 天，×4 時約為 2 年。 這些測量來自 40444，當時還不是腳本負責；730 秒接近半個標準年（每天 4 秒為 720 秒），即新的間隔（推斷）。
- 資源探勘（見下）使用同一個引擎呼叫並帶上城鎮，所以引擎中存在「城鎮附近」的產生（`company.script.tl:203`）。教學也用它（`tutorial_init.tl:23-24`）。

```engine
引擎如何設定每種類型的目標數（Industry Target Density、地圖面積、城鎮）、新產業放在哪裡，以及 50 年目標時間和指數 3 是否仍在使用，都在引擎中。沒有腳本解釋為什麼同一類型的多個產業會擠在一起出現（「九座煤礦擠在一起」）。
```

### 資源探勘

公司特權**資源探勘**在你選的城鎮附近尋找該資源的新產業：每月嘗試一次，機率從 20 % 升到 60 %，持續 6 個月（`company_util.tl:14-17`、`company.script.tl:300-308`、`company.script.tl:131-143`）。如果該資源有多種產業類型，依隨機順序嘗試（`company.script.tl:186-207`）。全部失敗則退還許可（`company.script.tl:107-111`）。

## 小知識

- 想讓原料產業擴展，就要從它那裡運貨：沒運走的產量會阻止擴展，無論有多少加速。
- 把加速貨物送到最大的礦場和農場：批量一樣，加成隨用地增加。
- 庫存不會損耗：可以提前送加速貨物，直到庫存上限（100）。
- 加速會增加噪音和汙染：煤礦場的汙染一個加速從 10 升到 15，兩個升到 20（`coal_mine.con.lua:99-117`）。
- 想要更少的新產業：在進階設定中把**產業密度目標**設為最低一段；無法設為零。
- 預設設定下閒置產業很少關閉；在頻繁時，偶爾裝點貨。

```check
official: "No goods have been consumed/produced in the last 10 years. No goods have been shipped from this industry in the last 10 years. [...] For abandoned industries there is a countdown of 730 days before the industry is effectively closed." ([Industries and Cargo](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:industriescargos))
scripts: 是 5 年而不是 10 年，且生產不算：只算裝載上車或被消耗的貨物。5 年後產業只是候選：每年以 1.1 %（極少）到 8.8 %（頻繁）的機率被標記。倒數如所述為 730 天。加速貨物每個產業 +50 % 到 +150 %，每批持續 3 個月。新產業：沒有開關設定，只有產業密度目標 ×2/3 到 ×1.5；地圖編輯器中沒有。
result: differs
```
