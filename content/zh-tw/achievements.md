---
title: 成就
summary: 遊戲腳本對每個自由遊戲成就檢查什麼、何時檢查，哪些成就只計入基礎遊戲的車輛、貨物與動物，以及哪些檢查交給引擎。
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | 由遊戲腳本自己解鎖的成就
fact: 500 m | 停靠山巔中列車停站時第一節車廂的高度
fact: < 1 % | 與我無關所需的城鎮聲望
fact: 10 | 集中管理中最近城鎮必須相同的地標數
---

官方 wiki 列出了 41 個成就。遊戲腳本 (`achievements.script.tl`) 自己解鎖其中 **17** 個，並為 **9 個跨遊戲計數器**提供資料；其餘的（戰役、天氣、城鎮規模、倉庫、利息、增益、汽車、1900-2000、2000 年代的蒸汽）在別處由引擎或平台檢查。每次檢查都先詢問引擎該成就是否仍可解鎖；模組或設定是否阻止它由引擎決定（`achievements.script.tl:714`，`achievements.script.tl:592`）。

## 腳本檢查的成就

| 成就 | 腳本檢查什麼 | 來源 |
|---|---|---|
| **包裹已抵達** | 一件貨物送達目的地 | `achievements.script.tl:255-259`，`achievements.script.tl:714-718` |
| **受命於人** | 完成一項補助 | `achievements.script.tl:275-278`，`achievements.script.tl:720-724` |
| **連環補助** | 連續完成 10 項補助，中間沒有失敗；補助失敗會把計數重設為 0 | `achievements.script.tl:277-283`，`achievements.script.tl:726-730` |
| **照護者** | 城鎮的送貨評價變為**卓越** | `achievements.script.tl:304-310`，`towns.script.tl:108-111`，`achievements.script.tl:732-736` |
| **城市發展** | 城鎮升級 | `achievements.script.tl:287-289`，`town_growth.script.tl:92` |
| **需求增加** | 城鎮產生新的貨物類型需求 | `achievements.script.tl:291-293`，`achievements.script.tl:750-754` |
| **與我無關** | 城鎮的聲望**下降**到 **1 %** 以下 | `achievements.script.tl:295-301`，`towns.script.tl:111-114` |
| **晉升** | 公司提升一個等級 | `achievements.script.tl:314-316`，`achievements.script.tl:762-766` |
| **職涯高峰** | 公司達到最高等級 | `achievements.script.tl:318-324`，`achievements.script.tl:768-772` |
| **園藝大師** | 在一次建造中只放置樹木（沒有移除任何東西，也不是透過植林） | `achievements.script.tl:413-444` |
| **完美主義者** | 同一座車站依序被拆除、重建、拆除、重建，中間沒有建造或移除其他車站 | `achievements.script.tl:338-384`，`achievements.script.tl:776-792` |
| **集中管理** | 包括總部在內，至少 10 座地標的最近城鎮相同 | `achievements.script.tl:355-363`，`achievements.script.tl:386-406`，`achievements.script.tl:449-477`，`achievements.script.tl:795-811` |
| **停靠山巔** | 你的某列列車到站時第一節車廂高於 **500 m** | `achievements.script.tl:489-499`，`achievements.script.tl:813-817` |
| **離岸作業** | 你的某架直升機抵達石油平台的站點 | `achievements.script.tl:502-532`，`achievements.script.tl:819-823` |
| **傳承船隊** | 基礎遊戲的每種船舶型號同時在你的船舶路線上運行 | `achievements.script.tl:825-866` |
| **第三類接觸** | 你點擊一個 UFO | `achievements.script.tl:883-896` |
| **時空管理者** | 你手動更改一天中的時間 | `achievements.script.tl:929-934` |

- **完美主義者**只計算增加或移除一整座車站的建造：為車站增加月台或模組不算（`achievements.script.tl:335-336`）。
- **集中管理**在每座地標完工時計數，算入當時離它最近的城鎮；被拆除的地標會從計數中移除，總部在升級時會轉到新的最近城鎮（`achievements.script.tl:466`、`achievements.script.tl:355-363`、`achievements.script.tl:386-406`）。每當某個城鎮的計數變化時都會檢查，因此已有 10 座或以上的城鎮也會解鎖（`achievements.script.tl:806`）。
- **傳承船隊**只在一種從未停過站的船舶型號到站時檢查；它看的是你船舶路線上的車輛，而不是車庫裡的船（`achievements.script.tl:826`，`achievements.script.tl:840-856`）。
- **與我無關**需要的是聲望，而不是其他評價：見[城鎮聲望](reputation.html)。

```tip scripts
停靠山巔檢查的是列車停下時第一節車廂的高度，而不是站房的高度。把車站建在 500 m 以上的山上，並讓一列列車開到那裡。
```

## 跨遊戲計數器

這些計數會在各局遊戲之間延續（由平台儲存）。腳本只傳送自上次檢查以來的變化。

| 計數器 | 成就 | 計入什麼 | 來源 |
|---|---|---|---|
| 軌道長度 | **環繞世界** | 日誌總長度（km）的增長；移除時不會扣除 | `achievements.script.tl:593-605` |
| 人口 | **全球人口** | 地圖人口相對於載入遊戲時人口的增長 | `achievements.script.tl:594`，`achievements.script.tl:607-615` |
| 乘客 | **客運先驅** | 在你的路線上完成行程的乘客 | `achievements.script.tl:270-272`，`achievements.script.tl:617-623` |
| 貨物 | **貨運先驅** | 送達的貨物 | `achievements.script.tl:625-631` |
| 氣候 | **大亨中的大亨** | 公司在該地圖達到最高等級時的地圖氣候 | `achievements.script.tl:633-649` |
| 收入 | **不義之財** | 你的收入累計，以十億計 | `achievements.script.tl:236-238`，`achievements.script.tl:651-672` |
| 貨物類型 | **銷售大師** | 基礎遊戲的每種貨物類型各送達一次 | `achievements.script.tl:20-22`，`achievements.script.tl:230-232`，`achievements.script.tl:674-689` |
| 車輛 | **鑑賞家** | 基礎遊戲的每種車輛型號各到站一次 | `achievements.script.tl:16-18`，`achievements.script.tl:469-481`，`achievements.script.tl:691-707` |
| 動物 | **動物愛好者** | 基礎遊戲的每種動物各點擊一次 | `achievements.script.tl:24-26`，`achievements.script.tl:809-834` |

- 模組中的車輛、貨物與動物永遠不計入這些計數器：只採用基礎遊戲的檔案（`::/vehicle`，`::/cargos`，`::/animal`）（`achievements.script.tl:16-26`）。
- 對於鑑賞家，車輛必須**抵達路線的站點**；只購買是不夠的。

```engine
成就是否仍可解鎖（isAchievementUnlockable）、計數器是否被關閉（areStatsDisabled）、各計數器的目標，以及腳本中沒有的 24 個成就，都由引擎與平台處理。官方 wiki 指出，使用非外觀類模組或遊戲設定偏離標準值時，通常無法取得成就。
```

## 模組與成就

使用模組本身**不會**關閉成就。決定因素有兩個：每個已啟用的模組是否被標記為 **cosmetic**（外觀類），以及遊戲設定是否維持標準值。

- 每個模組的 `mod.json` 中都有 `cosmetic` 旗標。遊戲自帶的 API 文件（資料夾 `api/tealdef`，欄位 `ModDesc.cosmetic`）寫道："If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing"（如果模組純屬外觀類，使用外觀類模組時仍可在遊戲中取得成就）。
- 官方 DLC 與戰役任務也是模組，而且全部被標記為外觀類（`dlcs/*/mod.json`、`mods/release/urbangames_campaign*/mod.json`）。
- 在新遊戲頁面與讀取遊戲頁面，遊戲會檢查已啟用模組的清單是否仍允許取得成就（`new_game_or_map_settings_page.tl:907-912`、`savegame_react_util.tl:1201-1203`）。如果不允許，難度旁會出現黃色標籤，顯示 **"Achievements cannot be earned (…)."**（無法取得成就），括號內是原因：**added mods**（新增了模組）、**created with mods**（使用模組建立，即下面的旗標）或 **foreign savegame**（其他使用者的存檔）（`savegame_react_util.tl:923-969`）。
- 每個存檔也有自己的旗標（`achievementsEarnable`）。如果它是關閉的，無論你現在選擇哪些模組，讀取頁面也會顯示這個黃色標籤（`savegame_react_util.tl:934-935`）。只有強制重新開啟成就的模組才會被再次檢查（`savegame_react_util.tl:938-939`）。
- 遊戲設定（難度與其他遊戲參數）是第二個原因：數值偏離標準值時，難度會顯示為 **"Custom"**（自訂）（`difficulty_util.tl:201-229`），而根據官方 wiki，此時無法取得成就。

所以，只使用外觀類模組且設定為標準值的遊戲仍然可以取得成就。只要有一個非外觀類模組，或設定偏離標準值，就足以阻擋成就；而存檔一旦被阻擋，就會一直被阻擋。

```engine
具體哪些設定算作「偏離標準值」，以及存檔旗標在何時被設定，由引擎決定，不在可讀的檔案中。
```

```tip scripts
遊戲本身的規則很明確：只有所有人都按同樣的規則玩，成就才有意義；否則還有什麼意思？靠鑽規則漏洞拿到的成就，算不上真正的成就。只要啟用了任何非外觀類模組，腳本就會阻擋成就；存檔一旦被阻擋，就會一直被阻擋。你不需要逐一檢查模組：難度旁出現黃色標籤，成就就是關閉的；沒有出現，成就就算數。推薦玩法：在標準設定、只用外觀類模組的遊戲中取得成就，把玩法類模組與自訂設定留給單獨的自由模式或沙盒遊戲。
```

## 小提示

- 每個「首次」成就都與上一次檢查相比較：需要在該成就仍未解鎖的遊戲中發生**新的**事件，存檔中舊的補助或等級不會再次計入（`achievements.script.tl:715`，`achievements.script.tl:869`）。
- 你的等級、補助與聲望分別在[公司等級、特權與總部](company.html)、[補助](subsidies.html)與[城鎮聲望](reputation.html)中說明。

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 腳本中有 17 個成就與 9 個計數器。它細化了官方說明：照護者指送貨評價達到卓越，與我無關指聲望低於 1 %，停靠山巔指第一節車廂高於 500 m，完美主義者指同一車站拆除-重建-拆除-重建，傳承船隊指基礎遊戲的所有船舶型號同時在路線上。計數器只計入基礎遊戲的車輛、貨物與動物。
result: refines
```
