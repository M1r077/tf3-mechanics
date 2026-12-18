---
title: Felicidade e conforto dos passageiros
summary: Como a classificação Felicidade do município é calculada a partir dos viajantes insatisfeitos, o que cada edifício de estação acrescenta ao conforto e de onde vem o conforto dos veículos.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-18
game: 40464
fact: +30 % | de conforto do Edifício Principal Grande
fact: ×2 | de peso para as viagens dentro do município
fact: 70 % | de viajantes insatisfeitos dão 0 no Normal
---

A Felicidade é uma das seis classificações do município. Os scripts pegam a fração de **viajantes insatisfeitos** do município e a transformam em uma classificação. Se um viajante está insatisfeito (espera, tempo de viagem, conforto) é decidido pelo motor do jogo, não pelos scripts.

## A classificação Felicidade

- O jogo conta os viajantes do município e quantos deles estão insatisfeitos: viagens **dentro** do município contam **duas vezes**, viagens para e a partir do município uma vez, moradores e visitantes da mesma forma (`town_util.tl:420-431`).
- Abaixo de 15 viajantes o jogo conta 15, assim um município pequeno com poucas pessoas insatisfeitas não é arruinado de uma vez (`town_util.tl:432-435`).
- A fração de viajantes insatisfeitos é então colocada entre dois limites definidos pela configuração **Sensibilidade de Felicidade**: no limite inferior ou abaixo a classificação é cheia, no limite superior ou acima é 0, e entre os dois cai de forma regular (`town_util.tl:436-443`).

| Sensibilidade | Predefinição | Classificação cheia até | Classificação 0 a partir de | Fonte |
|---|---|---|---|---|
| Desligado | - | sempre cheia | - | `town_util.tl:421-423` |
| ×0,5 | - | 20 % insatisfeitos | 84 % insatisfeitos | `difficulty_util.tl:46` |
| ×0,75 | Fácil | 2,5 % insatisfeitos | 77 % insatisfeitos | `difficulty_util.tl:112` |
| ×1 | Normal | 0 % insatisfeitos | 70 % insatisfeitos | `difficulty_util.tl:140` |
| ×1,5 | Difícil | 0 % insatisfeitos | 59 % insatisfeitos | `difficulty_util.tl:167` |
| ×2 | Muito Difícil | 0 % insatisfeitos | 49 % insatisfeitos | `difficulty_util.tl:194` |
| ×3 | - | 0 % insatisfeitos | 34 % insatisfeitos | `difficulty_util.tl:46` |

- Exemplo no Normal: 35 % de viajantes insatisfeitos dão uma Felicidade de 50 %.
- Como nas outras classificações, a mais baixa das seis define o crescimento do município (veja [Crescimento dos municípios](towns.html)).

## Conforto das estações

```diagram station_comfort
```

- O conforto de uma estação é **1 + a soma do conforto dos seus edifícios** (`modulesutil.lua:22-31`). Estações de trem, estações de ônibus e bonde, portos, aeroportos e aeródromos usam todos essa regra (`modular_station.script.lua:1250`, `modular_terminal.script.lua:2913`, `harbor_modular.script.lua:330`, `airport.script.lua:894`, `airfield.script.lua:556`).
- Os edifícios se somam: um Edifício Principal Grande e um Edifício Anexo Grande dão +45 %.
- O menu de construção mostra isso como "Conforto: +x %" (`construction_desc_react_util.tl:119-121`, `construction_desc_react_util.tl:774-777`).

| Edifício | Conforto | Fonte |
|---|---|---|
| Estação de trem, edifício principal: Edifício Principal Pequeno · Médio · Grande | +10 % · +20 % · +30 % | `main_building_1_era_a.module.lua:124`, `main_building_2_era_a.module.lua:122`, `main_building_3_era_a.module.lua:245` |
| Estação de trem, edifício anexo: Edifício Anexo Pequeno · Médio · Grande | +5 % · +10 % · +15 % | `side_building_1_era_a.module.lua:95`, `side_building_2_era_a.module.lua:139`, `side_building_3_era_a.module.lua:213` |
| Estação de ônibus e bonde: Edifício de Passageiros Pequeno · Grande | +5 % · +10 % | `era_a_passenger_building_10_10.module.lua:83`, `era_a_passenger_building_20_20.module.lua:129` |
| Porto: Edifício Pequeno · Edifício Grande · Edifício Principal Grande | +10 % · +25 % · +25 % | `passenger_dock_25_25.module.lua:164`, `passenger_dock_50_50.module.lua:181`, `passenger_dock_100_50.module.lua:258` |

- As eras B e C de cada edifício têm o mesmo valor da era A.
- O quanto o conforto da estação mantém satisfeito um passageiro esperando é definido pelo motor. Jogos criados antes dessa mudança de balanceamento (notas de versão 40459 e 40464) mantêm a força antiga ×1 (`mod.script.tl:14-15`, `mod.script.tl:271-273`); jogos mais novos usam um valor mais forte que não está nos scripts (desconhecido).

## Conforto dos veículos

- Cada modelo de veículo tem seu próprio conforto. Um modelo que não define nenhum recebe um valor padrão: 0,5 para trens, ônibus e bondes, 0,2 para aeronaves, 0,7 para navios (`base_mod.lua:46-61`).
- Em um trem, a barra **Conforto** usa o conforto mais baixo das partes com assentos; a locomotiva não o reduz (`vehicle_store_util.tl:311-314`).
- Um veículo desgastado perde conforto (veja [Veículos](vehicles.html)).
- Três pontos de referência dão +25 % de conforto a um tipo de veículo do seu município: Museu Naval (navios), Castelo Neuschwanstein (veículos rodoviários), Teatro de Ópera (trens) (veja [Pontos de referência](landmarks.html)).

## Bom saber

- **Estações superlotadas**: o jogo avisa "A estação está superlotada e os passageiros vão embora." (`overcrowding.script.tl:26-29`).
- A camada de satisfação dos passageiros e a janela dos moradores mostram quem está insatisfeito; os scripts só leem os totais.

```check
official: "Happiness reflects how well people's travel needs are met, including waiting times at stations and time spent travelling. The current situation is shown in the passenger satisfaction layer and details are provided when clicking on individual residents." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Classificação a partir da fração de viajantes insatisfeitos, viagens dentro do município contadas duas vezes, no mínimo 15 contados; limites definidos pela Sensibilidade de Felicidade; conforto da estação = 1 + a soma dos seus edifícios (de +5 % a +30 % cada); por que um viajante está insatisfeito é decidido pelo motor.
result: refines
```
