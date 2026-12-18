---
title: 보조금: 제안, 기한, 보상
summary: 네 가지 계약 유형, 실제로 무엇이 계약을 완료하는지, 얻는 것과 잃을 수 있는 것, 새 제안이 얼마나 자주 오는지.
domain: subsidies
official: gamemanual:management:subsidies
status: verified
updated: 2026-12-17
game: 40464
change: 40444 | 마을 연결: 2배가 되는 노선은 계약 완료 시 고정된다. 승객은 제안을 수락한 뒤에만 계산된다. 여객 차량이 있는 직통 노선이 하나라도 있으면 제안이 나오지 않는다.
fact: 4 | 자유 게임의 계약 유형
fact: 5 | 동시에 수락할 수 있는 최대 계약 수
fact: ×2 | 배송한 노선의 5년간 수입
fact: 0 | 제안 거절 시 페널티
---

보조금은 계약이다. 산업이나 마을이 과제를 제안하고, 수락하면 무언가를 받고, 기한 안에 완료하면 더 받으며, 기한을 놓치면 선지급금을 돌려주고 페널티까지 낸다. 제안을 거절하거나 만료되게 두는 것은 아무 비용도 없다.

```diagram subsidy_life
```

## 네 가지 계약 유형

```diagram subsidy_types
```

| 계약 | 대상 | 완료 조건 | 출처 |
|---|---|---|---|
| **산업 공급** | 아직 아무것도 생산한 적 없고, 맵 어딘가에서 이미 생산되는 화물이 필요한 산업(`deliver_cargo.script.tl:163`) | 그 산업으로 정해진 횟수만큼 배송, **투입 화물 중 아무거나** | `deliver_cargo.script.tl:60-67`, `deliver_cargo.script.tl:241-245`, `deliver_cargo.script.tl:480-487` |
| **마을 공급** | 마을이 요구하지만 전혀 받지 못하는 화물 | 마을 건물에 배송된 **그 화물**의 정해진 수량 | `deliver_cargo_town.script.tl:557-577` |
| **마을 연결** | 두 마을 | 두 마을 모두에 정차하는 노선에서 두 마을 사이 이동을 시작한 승객 **한 명** | `deliver_passengers.script.tl:260-287`, `subvention_util.tl:570-601` |
| **근로자 운송** | 이미 화물을 보내거나 받고 있고, 아직 부스트되지 않은 산업 | 그 산업의 근로자 부스트가 활성화됨(일자리의 절반) | `deliver_workers.script.tl:121-131`, `deliver_workers.script.tl:157-161` |

- 새 제안은 그 시점에 나타날 수 있는 유형 중 하나를 같은 확률로 고른다(`subventions.script.tl:147-169`).
- **산업 공급**과 **마을 공급**은 이동이 아니라 배송을 센다. 대상에 도착한 지급 대상 화물 한 단위마다 1이 더해진다. 환승도 허용된다(`deliver_cargo.script.tl:480-487`).
- **마을 연결**에는 승객 수 조건이 없다. 두 마을 사이에서 플레이어의 노선에 탄 첫 승객이 계약을 완료한다. "무환승"은 이 구간을 두 마을을 모두 지나는 노선 하나로 운행한다는 뜻이다. 두 마을 모두에서 이미 승객을 태우고, 승객을 나를 수 있는 차량이 있는 노선이 있으면 제안이 나오지 않는다(`deliver_passengers.script.tl:76-85`).
- 가까운 마을일수록 훨씬 잘 뽑힌다. 쌍의 가중치는 (거리 가중치)^7 × 100에, 엔진이 마을 위치에서 플레이어 인프라 격자로부터 읽는 두 마을 값(각각 최소 1)의 **평균**을 더한 것이다(`deliver_passengers.script.tl:167`, `deliver_passengers.script.tl:191`, `deliver_passengers.script.tl:196`). 거리 가중치는 1 km에서 1이고 20 km에서 0.01까지 고르게 줄어든다(`deliver_passengers.script.tl:165-167`, `deliver_passengers.script.tl:183-199`). 따라서 거리 부분은 5 km에서 약 19, 10 km에서 약 1이고, 약 15 km를 넘으면 거의 0이 되어 마을 값만 남는다.
- **마을 공급**은 맵 어딘가에서 이미 생산되는 화물을 우선한다. 다른 화물보다 16배 잘 뽑힌다(`deliver_cargo_town.script.tl:288-291`).
- 배송할 양은 **보조금 위험** 설정에 따라 정해진다.

| 보조금 위험 | 산업 공급 | 마을 공급(최대 마을 수요까지) | 출처 |
|---|---|---|---|
| 없음 | 10–50 | 10–30 | `deliver_cargo.script.tl:106-120`, `deliver_cargo_town.script.tl:171-194` |
| 타당함 | 50–100 | 30–100 | |
| 위험함 | 75–150 | 35–125 | |
| 아주 위험함 | 150–300 | 45–150 | |

## 무환승 연결이란?

**마을 연결** 카드는 "{fromTownName} 마을과 {toTownName} 마을을 잇는 무환승 연결부를 생성하고 두 마을 간에 승객을 운송하세요."라고 요구한다(`deliver_passengers.script.tl:14`).

- **각 마을에 정류장이 하나씩 있는 노선 하나.** 게임은 노선의 정류장을 차례로 살펴 각 정류장의 마을을 가져온다. 두 마을 각각에 정류장이 적어도 하나 있으면 그 노선이 인정된다. 다른 정류장, 정류장 순서, 차량 종류(버스, 트램, 열차, 선박, 항공기)는 상관없다(`subvention_util.tl:570-601`).
- **승객 한 명이 계약을 완료한다**. 제안을 수락한 뒤 한 마을의 정류장에서 다른 마을의 정류장까지 그 노선을 탄 첫 승객이며, 방향은 상관없다(`deliver_passengers.script.tl:260-287`, `deliver_passengers.script.tl:215-223`). 검사는 이 탑승만 보므로, 그 앞뒤에 노선을 갈아타는 것은 상관없을 것이다.
- **정류장의 마을**은 그 역 그룹의 첫 번째 역이 속한 마을이다(`town_util.tl:1762-1791`). 역이 어느 마을에 속하는지는 엔진이 정한다.
- 각 마을에 승객을 태우는 정류장이 있고 승객을 태우는 차량이 있는 노선이 하나라도 이미 있으면 **제안이 나오지 않는다**. 그런 노선은 모두 검사된다(`deliver_passengers.script.tl:76-85`). 두 마을 사이의 화물 전용 노선은 제안을 막지 않는다.
- 두 마을 중 하나, 또는 계약을 완료한 노선이 게임이 새 버전으로 보는 방식으로 바뀌면 계약은 **보조금 없어짐**으로 끝난다(`deliver_passengers.script.tl:237-245`).

```engine
역이 어느 마을에 속하는지(stationSystem.getTown), 승객이 정확히 언제 노선을 "이용하기 시작"하는지(OnStartedLineUsage), 노선의 어떤 편집이 새 버전으로 취급되는지는 엔진 쪽에서 정해진다. 완료 후 노선을 편집하면 수입 2배 효과가 끝나는지는 테스트하지 않았다.
```

## 보상과 페널티

모든 계약은 세 가지 목록을 가지며, 카드에 **수락 시**, **이행 시**, **실패 시**로 표시되며, 스크립트는 수락, 이행, 실패 때 이를 적용한다(`subvention_util.tl:449-471`). 실패하면 수락 시 받은 것을 모두 되돌려 주고, 페널티가 하나 더 붙는다. 마을 연결은 두 개로, 두 마을 모두에서 평판이 떨어진다(`subvention_util.tl:457-463`, `deliver_cargo.script.tl:140-142`, `deliver_passengers.script.tl:118-121`).

| 계약 | 수락 시 | 이행 시 | 실패 시 | 출처 |
|---|---|---|---|---|
| 산업 공급 | 현금 | **수입 2배** 효과만 | 선지급금 반환 + 벌금 | `deliver_cargo.script.tl:126-142` |
| 마을 공급 | 현금 **또는** 마을 평판 | 마을 경험치 **또는** 현금, 여기에 수입 2배 | 선지급금 반환 + 평판 하락 **또는** 벌금 | `deliver_cargo_town.script.tl:200-235` |
| 마을 연결 | 현금, 먼 마을일수록 많음 | **두** 마을 모두 마을 경험치, 여기에 수입 2배 | 선지급금 반환 + **두** 마을 모두 평판 하락 | `deliver_passengers.script.tl:112-126` |
| 근로자 운송 | 현금 | 현금 | 선지급금 반환 + 벌금 | `deliver_workers.script.tl:92-116` |

- **현금**(연도 보정 전): 선지급금 150만–375만 × 위험 계수(없음 ×2, 타당함 ×1, 위험함 ×0.75, 아주 위험함 ×0.5, 마을 연결과 근로자 운송은 ×0.625). 마을 연결은 여기에 거리 계수(0.3–3.0)를 더 곱한다. 벌금 300만–600만. 완료 지급액 375만–1125만(`deliver_cargo.script.tl:106-134`, `deliver_passengers.script.tl:89-113`, `deliver_workers.script.tl:64-104`). 모든 현금 금액에는 기본 설정 계수 `subventionFinancialRewardMultiplier`(`deliver_cargo.script.tl:126`)도 곱해지며, 그 값은 스크립트에 정해져 있지 않다.
- 금액은 인플레이션 설정이 아니라 **달력 연도**에 따라 커진다. 1900년 ×1에서 2000년 이후 ×4까지 균일하게 오르며, 1만 단위로 올림 처리된다(`finances_util.tl:87-90`). 재정에는 **보조금**으로 기록된다(`subvention_util.tl:126-135`).
- **마을 공급**은 제안이 생성될 때 은행 잔고가 1억 미만인 경우에만 완료 시 현금 지급과 현금 벌금을 가질 수 있다. 그 이상이면 제안 10건 중 1건만 여전히 그렇고, 나머지는 대신 마을 경험치를 주고 평판을 깎는다. 선지급금은 영향을 받지 않는다(`deliver_cargo_town.script.tl:200-235`).
- **마을 경험치**는 마을의 현재 레벨에 대한 비율로, 현재 레벨에서 다음 레벨까지 XP의 20 %–100 %다(`deliver_cargo_town.script.tl:222`, `town_growth.script.tl:605-608`). **마을 연결**에서는 거리 계수(1 km에서 0.3, 20 km에서 최대 3.0)가 곱해지므로 먼 마을은 여러 레벨이 오를 수 있다(`deliver_passengers.script.tl:101-103`, `deliver_passengers.script.tl:123-125`).
- 실패로 잃은 **평판**은 마을의 평판 평가에 **실패한 보조금**으로 표시된다(`towns.script.tl:405-429`). 수락 시 얻는 평판은 기존 페널티를 없앨 뿐, 최고치를 넘지 않는다(`town_util.tl:1562-1565`). 40464 이후, 개발이 꺼진 마을(샌드박스의 **마을 개발 활성화** 또는 미션)은 이렇게 평판을 잃지도 얻지도 않는다(`towns.script.tl:416`).

## 수입 2배 효과

- 계약 이행 후 **60개월**(5년) 동안 지속된다(`subvention_util.tl:286`, `subvention_util.tl:292`).
- **산업 공급**: 계약 기간 동안 그 산업에 배송한 노선으로 그 산업에 하는 배송(`deliver_cargo.script.tl:471-479`).
- **마을 공급**: 계약 화물을 배송한 노선으로 그 마을의 어느 건물에든 하는 배송, **화물 종류 무관**(`deliver_cargo_town.script.tl:557-567`).
- **마을 연결**: 두 마을 사이 승객, 직통 노선 **하나**에서만: 계약을 완료한 노선이다. 직통 노선이 여럿이어도 완료 후에는 더 이상 바뀌지 않는다(`deliver_passengers.script.tl:260-312`).
- 카드에 노선이 적혀 있다. 산업 공급과 마을 공급은 "2x Income for {duration} on All Supplying Lines"(`deliver_cargo.script.tl:40-41`, `deliver_cargo_town.script.tl:44-45`), 마을 연결은 "2x Income for {duration} on First Established Connection"(`deliver_passengers.script.tl:48-51`).
- **근로자 운송**은 수입 효과가 없다(`deliver_workers.script.tl:194-195`).
- 산업 공급과 마을 공급에서는, 계약 이행 후에야 배송을 시작한 노선은 아무것도 받지 못한다. 노선 목록은 계약 기간 동안에만 채워진다.
- 두 계약이 같은 지급을 두 번 두 배로 만들지는 않는다. 여러 계약이 해당하면 마지막 응답만 쓰인다(`subventions.script.tl:569-582`).

```tip scripts
**산업 공급이나 마을 공급의 2배 수입을 여러 노선에서 받고 싶다면, 계약이 이행되기 전에 모든 노선이 배송하게 한다.** 나중에 추가한 노선은 아무것도 받지 못한다. 마을 연결은 한 노선만, 계약을 완료한 노선만 2배가 된다. 2배로 만들고 싶은 노선이 첫 승객을 태우게 한다.
```

```engine
보조금의 ×2가 회사 랭크 배수(인플레이션 설정)와 어떻게 결합되는지는 엔진이 정한다. 두 스크립트는 지급마다 배수만 돌려준다. 지급 항목 하나가 무엇인지(아마 화물 한 단위 또는 승객 한 명)도 엔진이 정한다.
```

## 기한

기한은 수락할 때 시작된다. 화물이 멀리 이동해야 할수록 길고, 위험이 높을수록 짧다(위험 계수: 없음 ×2, 타당함 ×1, 위험함 ×0.75, 아주 위험함 ×0.5, 승객 및 근로자 계약은 ×0.625).

| 계약 | 기한(개월) | 사용하는 거리 | 출처 |
|---|---|---|---|
| 산업 공급, 마을 공급 | (6 + 32 × E) × 위험 계수 | 그 화물을 생산하는 가장 가까운 산업까지 | `deliver_cargo.script.tl:122-123` |
| 마을 연결 | (9 + 4 × E) × 위험 계수 | 두 마을 사이 | `deliver_passengers.script.tl:105-106` |
| 근로자 운송 | (6 + 15 × E) × 위험 계수 × 시대 계수(1940년 이전 ×1.75, 1980년 이전 ×1.25) | 가장 가까운 마을까지 | `deliver_workers.script.tl:75-87` |

E는 그 시대 최고 속도의 열차(1900년 120 km/h부터 1981년 이후 300 km/h까지)가 그 거리를 가는 데 걸리는 시간으로, 올림 처리하며 최소 1이다(`subvention_util.tl:486-489`, `vehicle_util.tl:225-230`).

- 수락하지 않은 제안은 약 **6개월**(150–210일) 뒤 페널티 없이 사라진다(`subvention_util.tl:284`, `subvention_util.tl:290`).
- **산업 공급** 또는 **근로자 운송** 계약이 진행되는 동안 대상 산업은 폐쇄되지 않는다. 예정된 폐쇄는 취소된다(`subvention_util.tl:473-484`).
- 계약 중에 대상이 사라지거나 다시 지어지면 게임은 **보조금 없어짐**을 표시하지만, 기한을 놓친 것과 똑같이 실패 페널티가 적용된다(`subventions.script.tl:172-190`, `subvention_util.tl:406-412`).
- 수락한 계약을 취소하는 버튼은 없다.

```engine
게임 내 한 달의 길이, 즉 기한의 실제 길이는 엔진이 정한다(getDefaultMonthDuration). 위의 공식은 게임 달력의 개월 단위다.
```

## 새 제안이 오는 빈도

- **보조금 사용 가능 정도**: 드물게, 가끔(기본값), 자주, 매우 자주는 각각 12, 6, 3, 1개월마다 새 제안을 하나씩 준다. **없음**은 보조금을 끈다(`subvention_util.tl:13-38`, `mod.script.tl:262-263`).
- 간격은 **회사 랭크**에 따라 길어진다. 랭크 1에서 ×1, 랭크 15에서 최대 ×2(`subvention_util.tl:19-22`).
- 제안을 **거절**하면 다음 간격이 절반이 된다. 수락하거나 새 제안이 오면 초기화된다(`subventions.script.tl:428`, `subventions.script.tl:394`, `subventions.script.tl:118`).
- 수락한 계약 **5건**이 진행 중인 동안에는 새 제안이 오지 않는다(`subventions.script.tl:23`, `subventions.script.tl:256-262`). 첫 제안은 반달 뒤에 온다(`subventions.script.tl:25`).
- 같은 대상(산업, 마을과 화물, 마을 쌍)은 기한을 놓치거나 실패한 뒤에도 **게임당 한 번만** 제안된다(`subventions.script.tl:107-113`, `subventions.script.tl:186`).
- 난이도 프리셋별 사용 가능 정도 / 위험(`difficulty_util.tl:104-105`, `difficulty_util.tl:132-133`, `difficulty_util.tl:159-160`, `difficulty_util.tl:186-187`): 쉬움 자주 / 없음, 보통 가끔 / 타당함, 어려움 드물게 / 위험함, **매우 어려움 없음**: 보조금이 전혀 없다.
- 매우 좋음 평가를 받은 마을에서만 보조금을 허용하는 마을 평가 검사는 존재하지만 꺼져 있다(`town_util.tl:1492-1498`, `deliver_cargo_town.script.tl:283-286`).

## 알아두면 좋은 점

- 대상이 쉬우면 부담 없이 수락하자. 거절하거나 무시하는 데는 비용이 없지만, **실패**하면 선지급금 반환에 더해 선지급금보다 클 수 있는 벌금을 낸다.
- **마을 공급**과 **산업 공급**은 혜택을 받을 모든 노선으로 배송을 시작하자. 계약 기간 동안 배송한 노선만 5년간 수입 2배를 받는다.
- 멀리 떨어진 마을끼리의 **마을 연결**은 마을 경험치를 가장 많이 주며, 승객 한 명이면 된다.
- **산업 공급**은 완료 시 추가 지급이 없다. 보상은 수입 2배뿐이다.

```check
official: "Accept an offer to begin the contract; declining it has no penalty." "Possible rewards include town experience, an additional payment, or a limited-time 2x income effect on eligible transport lines." "The upfront reward is reversed, and an additional fine or loss of town reputation may apply." ([Subsidies](https://wiki.transportfever3.com/doku.php?id=gamemanual:management:subsidies))
scripts: 네 가지 유형. 마을 연결은 승객 한 명으로 완료. ×2는 계약 기간 동안 배송한 노선에 60개월 지속. 산업 공급은 ×2만 준다. 금액은 연도에 따라 보정(×1–×4). 새 제안은 1–12개월마다 하나, 회사 랭크가 높으면 더 길다. 최대 5건 수락. 각 대상은 게임당 한 번만 제안된다.
result: refines
```
