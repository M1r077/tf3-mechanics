---
title: 승객 행복감과 편안함
summary: 마을의 행복감 평가가 불만족한 이동자로부터 어떻게 계산되는지, 역의 각 건물이 편안함에 얼마를 더하는지, 운송 수단의 편안함은 어디서 오는지.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | 대형 승객 본관의 편안함
fact: ×2 | 마을 안 이동의 가중치
fact: 70 % | 보통에서 0을 주는 불만족한 이동자
---

행복감은 마을의 여섯 가지 평가 중 하나다. 스크립트는 마을의 **불만족한 이동자** 비율을 가져와 평가로 바꾼다. 이동자 한 명이 불만족한지(대기, 이동 시간, 편안함)는 스크립트가 아니라 게임 엔진이 정한다.

## 행복감 평가

- 게임은 마을의 이동자와 그중 불만족한 수를 센다. 마을 **안**의 이동은 **두 번**, 마을로 오가는 이동은 한 번 세며, 주민과 방문자 모두 같다(`town_util.tl:420-431`).
- 이동자가 15명 미만이면 15명으로 세므로, 불만족한 사람이 몇 명 있는 작은 마을이 한 번에 무너지지 않는다(`town_util.tl:432-435`).
- 불만족한 이동자의 비율은 **행복감 민감도** 설정이 정하는 두 한계 사이에 놓인다. 아래 한계 이하이면 평가는 최고, 위 한계 이상이면 0이고, 그 사이에서는 고르게 내려간다(`town_util.tl:436-443`).

| 민감도 | 프리셋 | 최고 평가 한도 | 평가 0 시작 | 출처 |
|---|---|---|---|---|
| 끄기 | - | 항상 최고 | - | `town_util.tl:421-423` |
| ×0.5 | - | 불만족 20 % | 불만족 84 % | `difficulty_util.tl:46` |
| ×0.75 | 쉬움 | 불만족 2.5 % | 불만족 77 % | `difficulty_util.tl:112` |
| ×1 | 보통 | 불만족 0 % | 불만족 70 % | `difficulty_util.tl:140` |
| ×1.5 | 어려움 | 불만족 0 % | 불만족 59 % | `difficulty_util.tl:167` |
| ×2 | 매우 어려움 | 불만족 0 % | 불만족 49 % | `difficulty_util.tl:194` |
| ×3 | - | 불만족 0 % | 불만족 34 % | `difficulty_util.tl:46` |

- 보통의 예: 불만족한 이동자가 35 %이면 행복감은 50 %다.
- 다른 평가와 마찬가지로 여섯 중 가장 낮은 것이 마을 성장을 정한다([마을 성장](towns.html) 참조).

## 역의 편안함

```diagram station_comfort
```

- 역의 편안함은 **1 + 건물들의 편안함 합계**다(`modulesutil.lua:22-31`). 기차역, 버스·트램 정류장, 항구, 공항, 비행장 모두 이 규칙을 쓴다(`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- 건물은 더해진다. 대형 승객 본관과 대형 보조 건물을 합치면 +45 %다.
- 건설 메뉴에는 "편안함: +x %"로 표시된다(`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| 건물 | 편안함 | 출처 |
|---|---|---|
| 기차역 본관: 소형 · 중형 · 대형 승객 본관 | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| 기차역 보조 건물: 소형 · 중형 · 대형 보조 건물 | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| 버스·트램 정류장: 소형 · 대형 승객 건물 | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| 항구: 소형 건물 · 대형 건물 · 대형 본관 | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- 각 건물의 시대 B와 C는 시대 A와 같은 값이다.
- 역의 편안함이 기다리는 승객을 얼마나 만족시키는지는 엔진이 정한다. 이 밸런스 변경(릴리스 노트 40459, 40464) 전에 만든 게임은 예전 강도 ×1을 유지한다(`mod.script.tl:14-15`, `mod.script.tl:271-273`). 새 게임은 스크립트에 없는 더 강한 값을 쓴다(알 수 없음).

## 운송 수단의 편안함

- 운송 수단 모델마다 고유한 편안함이 있다. 값을 정하지 않은 모델은 기본값을 받는다: 열차, 버스, 트램 0.5, 항공기 0.2, 선박 0.7(`base_mod.lua:46-61`).
- 열차에서 **편안함** 막대는 좌석이 있는 차량 중 가장 낮은 편안함을 쓴다. 기관차는 이를 낮추지 않는다(`vehicle_store_util.tl:311-314`).
- 낡은 운송 수단은 편안함을 잃는다([운송 수단](vehicles.html) 참조).
- 세 랜드마크가 그 마을의 한 종류 운송 수단에 편안함 +25 %를 준다: 선박 박물관(선박), 노이슈반슈타인 성(도로 운송 수단), 오페라 하우스(열차)([랜드마크](landmarks.html) 참조).

## 알아 두면 좋은 점

- **혼잡한 역**: 게임은 "정류장이 붐비고 있어, 승객들이 떠나게 됩니다."라고 경고한다(`overcrowding.script.tl:26-29`).
- 승객 만족도 레이어와 주민 창에서 누가 불만족한지 볼 수 있다. 스크립트는 합계만 읽는다.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: 불만족한 이동자 비율로 평가하며, 마을 안 이동은 두 번 세고, 최소 15명으로 센다. 한계는 행복감 민감도가 정한다. 역의 편안함 = 1 + 건물 합계(각 +5 %~+30 %). 이동자 한 명이 불만족한 이유는 엔진이 정한다.
result: refines
```
