---
title: 汙染與噪音
summary: 什麼會產生噪音和汙染，建築何時排放更多，城鎮如何評價它，以及產業綠化和淨化廠實際做什麼。
domain: emission
official: gamemanual:simulation:towns#town_authority_rating
status: verified
updated: 2026-12-17
game: 40464
fact: 65–80 dB | 城鎮噪音：65 時滿分，80 時為零
fact: 60–74 | 城鎮汙染，按腳本的對數刻度（不是聲音大小）：60 時滿分，74 時為零
fact: −90 % | 綠化後產業的噪音和汙染
fact: 700 m | 淨化廠的作用範圍
---

車輛、軌道、道路、車站、車庫、貨物倉庫和產業都會產生**噪音**和**汙染**。城鎮的兩項評價**噪音**和**汙染**，把到達城鎮的量與固定界限比較。評價差會降低城鎮管理機關評價，進而降低成長（見 [城鎮](towns.html)）。

## 建築何時排放更多

一個遊戲腳本每隔幾次更新，在安靜水準與繁忙水準之間設定四類建築的排放（`emissions.script.tl:13-23`）：

| 建築 | 何時排放更多 | 來源 |
|---|---|---|
| **產業** | 生產時，每次加成（貨物或工人）再增加；所有輸出庫存同時滿時，水準減半（生產 → 閒置，加成兩次 → 生產） | `emissions.script.tl:170-217` |
| **車站** | 越繁忙越多：等待的人和貨物與容量相比 | `emissions.script.tl:233-244` |
| **車庫**、**維修站** | 使用其維修的車輛越多越多 | `emissions.script.tl:245-256` |
| **貨物倉庫** | 庫存越滿越多 | `emissions.script.tl:259-272` |

- 每個產業都有自己的四個等級：閒置、生產、加成一次、加成兩次（`industryutil.lua:508-517`；預設的 0 / 78 / 84 / 88 只用於沒有自己數值的產業）。大多數產業閒置時也會少量排放：煤礦的汙染為 2 → 10 → 15 → 20，它的田地為 2 → 30 → 45 → 60（`coal_mine.con.lua:102-138`，見 [產業](industries.html)）。
- 所有輸出庫存都滿的產業，水準會減半（`emissions.script.tl:197-200`）：為它提供運輸會提高它的汙染。
- 車輛和軌道也會排放；在**車輛維修效果**設定下，狀況差的車輛排放更多（見 [成本、維護費與貸款](costs.html)）。

## 建造選單顯示什麼

| 建築 | 噪音 | 汙染 | 來源 |
|---|---|---|---|
| 港口 | 180–280 | 180–280 | `harbor_modular.tl:86-87` |
| 機場 | 8–56 | 80–560 | `airport.tl:28-29` |
| 火車站 | 25 | 45–350 | `modular_station.con.lua:97-98` |
| 鐵路車庫 | 50 | 100 | `rail_depot.con.lua:32-33` |
| 道路與電車車庫 | 40 | 80 | `road_depot.con.lua:30-31`，`tram_depot.con.lua:32-33` |
| 地下車站 | 40 | 80 | `underground_station.con.lua:82-83` |
| 卡車與公車站 | 1–10 | 12–76 | `modular_terminal.con.lua:67-68`, `modular_terminal.con.lua:121-122` |
| 維修站 | 20 | 40–50 | `road_maint_station.con.lua:30-31`，`rail_maint_station.con.lua:30-31` |
| 貨物倉庫 | 20 | 50（通用）或 100（專用） | `warehouses/warehouse.tl:52`, `warehouses/warehouse.tl:74-75` |

兩個數值是選單顯示的範圍，從最低到最高，與旁邊的價格範圍一樣（`construction_desc_react_util.tl:733-746`）；只有一個數值時就是單一數值。運作時，每座建築越繁忙排放越多（見上表）。讓港口、機場和大型貨運站遠離住宅。

## 城鎮如何評價

| 評價 | 測量 | 滿分 | 零 | 來源 |
|---|---|---|---|---|
| **噪音** | 城鎮建築處的噪音 | 65 dB 或以下 | 80 dB | `town_util.tl:372-382`，`emission_config.tl:10-11` |
| **汙染** | 城鎮面積每個 16 m 格子的平均汙染（面積按最少 5、最多 10 km² 計），換算成腳本的對數刻度（「dB」） | 60 或以下 | 74 | `town_util.tl:347-370`，`emission_config.tl:23-30` |

- 只有**住宅**區受噪音影響；商業和工業建築不受影響（官方 wiki）。住宅的視窗顯示其位置的噪音（`town_building.tl:165-183`）。
- 汙染按整個面積平均，所以遠離中心的一個汙染源，在大城鎮中比在小城鎮中分量更輕。
- **40464 起的新遊戲**（包括在已儲存地圖上開始的新遊戲）：產業的噪音和汙染按其規模加權，即生產係數 ÷ 0.58；小產業排放更少，大產業更多。城鎮面積 10 km² 的上限取消。40464 之前儲存的遊戲保留舊規則，其中已綠化的產業保留 −80 %(`emissions.script.tl:211-214`、`industry_spawn_util.tl:36-49`、`temperate.eco.lua:193`、`town_util.tl:355-359`、`emission_legacy_util.tl:41-50`、`emissions.script.tl:320-330`)。
- **噪音靈敏度**和**汙染靈敏度**設定會移動界限：兩倍的靈敏度相當於 +3 dB（`town_util.tl:365-367`，`town_util.tl:378-380`）。汙染使用與噪音相同的對數刻度（10·log10）：+3「dB」表示汙染加倍。它不是聲音大小。

| 檔位 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 來源 |
|---|---|---|---|---|---|---|---|---|
| 噪音 | 關閉（始終滿分） | ×¼ | ×½ | ×1 | ×1.4 | ×1.8 | ×3.5 | `difficulty_util.tl:48` |
| 汙染 | 關閉（始終滿分） | ×¼ | ×½ | ×1 | ×1.7 | ×3 | ×5 | `difficulty_util.tl:49` |

預設簡單、中等、困難和非常困難使用檔位 3、4、5 和 6（`difficulty_util.tl:114-115`，`difficulty_util.tl:142-143`，`difficulty_util.tl:169-170`，`difficulty_util.tl:196-197`）。

## 產業綠化

| | | 來源 |
|---|---|---|
| 效果 | 產業的噪音和汙染 ×0.1（−90 %），永久 | `emission_config.tl:32`，`emissions.script.tl:15-17`, `emissions.script.tl:202-209` |
| 次數 | 公司等級 3 時 1 次，6 時 2 次，9 時 3 次，12 時 4 次，15 時 5 次：共 15 次(`industry_greenify_tool.script.tl:102`、`company_static_util.tl:76-92`) |
| 限制 | 每個產業一次；第二次嘗試不消耗許可 | `company.script.tl:486-493` |

- 效果綁定在該版本的產業上：產業被重建時效果消失（`emissions.script.tl:204-208`）。
- 最佳用法：緊鄰城鎮的最繁忙產業，因為加成後的產業排放最多。

## 淨化廠

一項公司特權，可清除周圍的汙染。

| | | 來源 |
|---|---|---|
| 價格 | 1 億 | `pollution_cleanup_facility.script.lua:560` |
| 每年維護費 | 1000 萬 | `pollution_cleanup_facility.script.lua:561` |
| 可用 | 公司等級 10 時 15 個 | `pollution_cleanup_facility.con.lua:106-108` |
| 需要 | **機械**：每週期 8 個，每年兩個週期；20 名工人 | `pollution_cleanup_facility.con.lua:43-60` |
| 範圍 | 700 m | `pollution_cleanup_facility.con.lua:72-99` |

| 狀態 | 汙染 | 噪音 | 來源 |
|---|---|---|---|
| 閒置（無機械） | −50 | 20 | `pollution_cleanup_facility.con.lua:74-79` |
| 運作中 | −10,000 | 80 | `pollution_cleanup_facility.con.lua:80-85` |
| 加成一次 | −20,000 | 160 | `pollution_cleanup_facility.con.lua:86-91` |
| 加成兩次 | −40,000 | 200 | `pollution_cleanup_facility.con.lua:92-97` |

最後一級需要加成規則，而淨化廠沒有：有工人時它最多達到 −20,000（`pollution_cleanup_facility.con.lua:51-58`，`emissions.script.tl:176-184`）。

- 沒有機械時它幾乎沒用：必須像產業一樣供應。
- 它很吵：蓋在住宅區以外，距離汙染區 700 m 以內。
- 它的工人加成係數為 ×2（`pollution_cleanup_facility.script.lua:549`）。見 [工人](workers.html)。

## 小提示

- 打開城鎮視窗或噪音與汙染圖層，可以看到評價和熱點。
- 產業所有輸出庫存都滿時，排放水準減半，但你會失去它的貨物：與其餓著產業，不如讓城鎮搬開。
- [Platform Details](https://mod.io/g/transportfever3/m/platform-details) 和 [Second Screen Dashboard](https://mod.io/g/transportfever3/m/second-screen-dashboard) 可以幫你找到最繁忙的車站。

```engine
引擎計算噪音和汙染地圖、數值如何擴散、車輛和軌道的排放，以及產業何時重建。腳本只設定每座建築的水準和城鎮的界限。
```

```check
official: "Noise reflects noise levels in residential areas." "Pollution reflects pollution levels across the town area." 住宅區 "is sensitive to noise"；商業區 "is robust against the influence of noise"。([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: 噪音評價 65 → 80 dB，汙染 60 → 74 dB，按 5–10 km² 平均；靈敏度增加 10·log10 dB；產業、車站、車庫和貨物倉庫繁忙時排放更多；所有輸出庫存都滿時產業排放水準減半；綠化每個產業一次 −90 %；淨化廠在 700 m 內最多清除 20,000 汙染（40,000 已定義，但需要加成規則），並需要機械。
result: refines
```
