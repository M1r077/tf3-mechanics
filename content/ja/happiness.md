---
title: 乗客の幸福度と快適度
summary: 町の評価「幸福度」が不満のある移動者からどう計算されるか、駅の各建物が快適度にいくら加えるか、車両の快適度がどこから来るか。
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | 旅客用大型メインビルの快適度
fact: ×2 | 町の中の移動の重み
fact: 70 % | ノーマルで評価 0 になる不満のある移動者
---

幸福度は町の 6 つの評価の 1 つである。スクリプトは町の**不満のある移動者**の割合を取り、それを評価に変える。1 人の移動者が不満かどうか（待ち時間、移動時間、快適度）はスクリプトではなくゲームエンジンが決める。

## 幸福度の評価

- ゲームは町の移動者と、そのうち不満のある人数を数える。町の**中**の移動は **2 回**、町への移動と町からの移動は 1 回数え、住民も訪問者も同じである（`town_util.tl:420-431`）。
- 移動者が 15 人未満なら 15 人として数えるので、不満な人が数人いる小さな町がすぐに崩れることはない（`town_util.tl:432-435`）。
- 不満のある移動者の割合は、**幸福度感度** 設定が決める 2 つの境界の間に置かれる。下の境界以下なら評価は満点、上の境界以上なら 0、その間では一定の割合で下がる（`town_util.tl:436-443`）。

| 感度 | プリセット | 満点の上限 | 評価 0 の下限 | ソース |
|---|---|---|---|---|
| オフ | - | 常に満点 | - | `town_util.tl:421-423` |
| ×0.5 | - | 不満 20 % | 不満 84 % | `difficulty_util.tl:46` |
| ×0.75 | イージー | 不満 2.5 % | 不満 77 % | `difficulty_util.tl:112` |
| ×1 | ノーマル | 不満 0 % | 不満 70 % | `difficulty_util.tl:140` |
| ×1.5 | ハード | 不満 0 % | 不満 59 % | `difficulty_util.tl:167` |
| ×2 | ベリーハード | 不満 0 % | 不満 49 % | `difficulty_util.tl:194` |
| ×3 | - | 不満 0 % | 不満 34 % | `difficulty_util.tl:46` |

- ノーマルの例：不満のある移動者が 35 % なら幸福度は 50 % になる。
- ほかの評価と同じく、6 つのうち最も低いものが町の成長を決める（[町の成長](towns.html) を参照）。

## 駅の快適度

```diagram station_comfort
```

- 駅の快適度は **1 + その建物の快適度の合計** である（`modulesutil.lua:22-31`）。鉄道駅、バス・路面電車の駅、港、空港、飛行場はすべてこの規則を使う（`modular_station.script.lua:1250`、`modular_terminal.script.lua:2913`、`harbor_modular.script.lua:330`、`airport.script.lua:894`、`airfield.script.lua:556`）。
- 建物は足し合わされる。旅客用大型メインビルと旅客用大型補助建造物で +45 % になる。
- 建設メニューでは「快適度： +x %」と表示される（`construction_desc_react_util.tl:119-121`、`construction_desc_react_util.tl:774-777`）。

| 建物 | 快適度 | ソース |
|---|---|---|
| 鉄道駅のメインビル：小型メインビル・旅客用中型メインビル・旅客用大型メインビル | +10 %・+20 %・+30 % | `main_building_1_era_a.module.lua:124`、`main_building_2_era_a.module.lua:122`、`main_building_3_era_a.module.lua:245` |
| 鉄道駅の補助建造物：小型補助建造物・旅客用中型補助建造物・旅客用大型補助建造物 | +5 %・+10 %・+15 % | `side_building_1_era_a.module.lua:95`、`side_building_2_era_a.module.lua:139`、`side_building_3_era_a.module.lua:213` |
| バス・路面電車の駅：旅客用小型建造物・旅客用大型建造物 | +5 %・+10 % | `era_a_passenger_building_10_10.module.lua:83`、`era_a_passenger_building_20_20.module.lua:129` |
| 港：小型建造物・大型建造物・大型メインビル | +10 %・+25 %・+25 % | `passenger_dock_25_25.module.lua:164`、`passenger_dock_50_50.module.lua:181`、`passenger_dock_100_50.module.lua:258` |

- 各建物の時代 B と C は時代 A と同じ値である。
- 駅の快適度が待っている乗客をどれだけ満足させるかはエンジンが決める。このバランス変更（リリースノート 40459 と 40464）より前に作られたゲームは古い強さ ×1 のままである（`mod.script.tl:14-15`、`mod.script.tl:271-273`）。新しいゲームはスクリプトにない、より強い値を使う（不明）。

## 車両の快適度

- 車両モデルにはそれぞれ快適度がある。設定のないモデルには既定値が入る：列車、バス、路面電車は 0.5、航空機は 0.2、船舶は 0.7（`base_mod.lua:46-61`）。
- 列車では、**快適度** バーは座席のある車両の中で最も低い快適度を使う。機関車はそれを下げない（`vehicle_store_util.tl:311-314`）。
- 傷んだ車両は快適度を失う（[車両](vehicles.html) を参照）。
- 3 つのランドマークが、その町の 1 種類の車両に快適度 +25 % を与える：海事博物館（船舶）、ノイシュヴァンシュタイン城（道路車両）、オペラハウス（列車）（[ランドマーク](landmarks.html) を参照）。

## 知っておくと便利

- **混雑した駅**：ゲームは「駅が混雑しているため、乗客が立ち去ろうとしています。」と警告する（`overcrowding.script.tl:26-29`）。
- 乗客満足度レイヤーと住民ウィンドウで誰が不満かがわかる。スクリプトは合計だけを読む。

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: 評価は不満のある移動者の割合から決まり、町の中の移動は 2 回数え、最低 15 人として数える。境界は幸福度感度が決める。駅の快適度 = 1 + 建物の合計（各 +5 %～+30 %）。1 人の移動者が不満になる理由はエンジンが決める。
result: refines
```
