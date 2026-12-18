---
title: Reputação dos municípios
summary: O que baixa a avaliação Reputação de um município, com que rapidez ela volta, o que celebrações e campanhas de marketing fazem de verdade, e por que uma estrada cortada entre dois municípios custa tanto.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-17
game: 40464
fact: −33 % | por conexão principal interrompida com outro município
fact: ≈ 67 % | recuperados por ano na velocidade de calendário ×1 (≈ 200 % durante uma campanha de marketing); a janela do município mostra 33 % e 100 %
fact: 0,25 % | por árvore adulta removida perto do município
fact: 20 mi m³ | de obras no terreno custam toda a reputação
---

A **Reputação** é uma das seis avaliações da janela do município, e a Autoridade do Município usa a **mais baixa** delas (veja [Crescimento dos municípios](towns.html)). Ela começa em 100 % e só cai pelo que **você** constrói ou falha: obras no terreno, árvores e rochas removidas, edifícios do município demolidos, subsídios fracassados e conexões principais cortadas. O tempo, as celebrações e as campanhas de marketing a trazem de volta.

```diagram rep_recovery
```

## O que a baixa

Cada construção que você confirma é verificada antes de ser aplicada; o custo vai para o município afetado (`towns.script.tl:347-376`, `town_util.tl:980-998`). Só as suas construções contam, e no editor de mapas nada conta (`town_util.tl:996-998`, `towns.script.tl:298`, `towns.script.tl:347`).

| Motivo na janela do município | O que custa reputação | Fonte |
|---|---|---|
| **Árvores Removidas** | 0,25 % por árvore, × o fator de distância até o município mais próximo, × o tamanho da árvore (árvores pequenas contam menos) | `town_util.tl:1062-1068`, `town_authority_config.res.lua:5`, `model_metadata_util.lua:655-680` |
| **Rochas Removidas** | 0,25 % por rocha, × o fator de distância | `town_util.tl:1066-1067`, `town_util.tl:802-803` |
| **Paisagismo** | 0,000005 % por m³ de terreno elevado **ou** rebaixado: 20 milhões de m³ = 100 %. Também conta o terreno moldado por trilhos, estradas e edifícios (reduzido a partir de 10.000 m², pela metade a partir de 50.000 m²) a 0,000025 % por m³ (4 milhões de m³ = 100 %), e o volume líquido de túneis novos | `town_authority_config.res.lua:7-10`, `town_util.tl:1163-1187`, `town_util.tl:1321-1354` |
| **Edifícios Demolidos** | 100 % para 40,5 % da capacidade de um distrito removida (moradias, lojas ou empregos daquele município) | `town_authority_config.res.lua:6`, `town_util.tl:1083-1102` |
| **Subsídio Fracassado** | Abastecer Município: uma penalidade sorteada, a perda de reputação (de 10 % até 60–90 % conforme o risco) ou uma multa; sempre a perda de reputação se nenhuma multa for oferecida. Conectar Municípios: 10–100 % × o fator de distância, nos **dois** municípios (veja [Subsídios](subsidies.html)) | `deliver_cargo_town.script.tl:208-216`, `deliver_cargo_town.script.tl:215-217`, `deliver_cargo_town.script.tl:231`, `deliver_passengers.script.tl:120-121`, `towns.script.tl:426-427` |
| **Conexões Principais Interrompidas** | **1/3** por outro município cuja conexão principal está cortada ou longa demais | `town_util.tl:310-328`, `town_util.tl:1526` |

- Cada motivo tem limite de 100 % (`town_util.tl:1529-1538`).
- Durante a construção, a dica mostra **Reputação: −x %**, com o número de municípios atingidos quando são vários (`proposal_strings.script.tl:10-51`). Ela conta o custo a partir de uma avaliação cheia.
- Plantar árvores ou colocar rochas só anula **Árvores Removidas** ou **Rochas Removidas**, com os mesmos 0,25 % por unidade. Não faz nada pelos outros motivos, nem com a reputação cheia (`town_util.tl:1146-1156`, `town_util.tl:1548-1559`).
- A opção Reputação de um novo jogo é **Desligado** ou **Ligado** (Ligado em todas as predefinições). Desligado significa avaliação cheia, sempre (`difficulty_util.tl:44`, `difficulty_util.tl:110`, `town_util.tl:330-333`).
- **Desde a 40464**, um município com o desenvolvimento desligado (sandbox **Ativar Desenvolvimento de Município**, ou uma missão) ignora esses eventos: sua reputação não cai nem sobe. Uma classificação Muito Ruim não desliga o desenvolvimento (`towns.script.tl:359`, `towns.script.tl:416`, `town_eow.script.tl:1037-1038`, `town_development.tl:7-8`).

```engine
Com que rapidez o fator de distância cai entre um município e uma árvore removida, que volume de terreno cada município recebe, as árvores removidas automaticamente por um trilho ou uma estrada, e quais estradas contam como conexão principal de um município (e quando uma viagem é "longa demais") são valores do motor (getImpactFromDistance, getTerrainBrushVolumeImpact, getTerrainAlignmentImpact, getAutoRemovalEntityImpact, getTownProblems).
```

## Conexões principais cortadas

Uma conexão principal conta como cortada quando o jogo avisa **A conexão rodoviária entre as cidades foi interrompida** ou **O tempo de viagem entre as cidades é muito longo** (`town_util.tl:312-314`, `town_warning.script.tl:7-22`). Cada outro município envolvido custa 1/3, e a avaliação mostra isso **na hora** (`town_util.tl:335-337`):

| Conexões cortadas | Reputação no máximo | Avaliação | Fonte |
|---|---|---|---|
| 1 | 67 % | Muito Boa | `town_util.tl:901-903` |
| 2 | 33 % | Medíocre | `town_util.tl:901-903` |
| 3 | 0 % | Muito Ruim: o município para de crescer | `town_util.tl:548-574` |

- Enquanto o corte dura, a penalidade também é gravada na pontuação salva, passo a passo, ao longo de 3 meses (`towns.script.tl:208-216`). Depois que você conserta a estrada, essa parte gravada só volta na velocidade normal de recuperação: um corte longo continua custando reputação por um tempo.
- 67 % fica exatamente no limite de Muito Boa: qualquer outra pequena perda leva o município a Boa.

```tip scripts
**Construa a estrada nova antes de remover a antiga.** Cada conexão principal cortada custa um terço da reputação de uma vez, e quanto mais dura, mais demora para voltar.
```

## Como ela volta

- **Sozinha**: um nível (1/6) a cada 3 meses de tempo de jogo (360 s), a cada mês (120 s) durante uma campanha de marketing (`towns.script.tl:192-206`). Na velocidade de calendário ×1 são cerca de **67 %** por ano, **200 %** com campanha: de 0 % ao máximo em cerca de 1,5 ano. A janela do município mostra **Recuperação Anual** 33 % e 100 %: textos fixos, metade da velocidade real (`town_react_util.tl:1067`). Medido num município de teste: um nível a cada 358 s, a cada 120 s com campanha.
- A recuperação divide o ganho entre todos os motivos; ela nunca passa das conexões cortadas ainda abertas (`town_util.tl:1567-1605`).
- As **celebrações** somam **+50 %** pelo primeiro passageiro que embarca numa das suas linhas num município, +50 % pela primeira carga entregue a um município, +50 % a cada subida de nível do município, e +20 % ao município mais próximo pela primeira carga entregue a cada indústria (`celebrations.script.tl:181-273`). A mensagem termina então com **Reputação da aldeia melhorada.** ou **Reputação melhorada em …** (`celebration_react_util.tl:63-75`). Elas só contam se a reputação estiver abaixo do que as conexões principais cortadas ainda permitem (cheia menos 1/3 por conexão cortada) e a configuração Reputação estiver em Ligado, e não nas missões de campanha (`celebrations.script.tl:79-93`, `celebrations.script.tl:140-142`).
- **Abastecer Município** dá ao aceitar um adiantamento em dinheiro ou de +5 % a +20 % × o fator de risco, sorteado (`deliver_cargo_town.script.tl:203-206`, `deliver_cargo_town.script.tl:226-228`). Como todo ganho, só remove perdas existentes (`towns.script.tl:418-424`).

## Campanha de marketing

| O quê | Valor | Fonte |
|---|---|---|
| Preço | 10 M × fator do ano: 4 M em 1900 até 25 M em 2020, arredondado a 1 M | `marketing_campaign_tool.script.tl:9-14` |
| Exige | uma licença das vantagens da empresa | `marketing_campaign_tool.script.tl:83-95`, `company.script.tl:417-424` |
| Duração | um ano | `marketing_campaign_tool.script.tl:136` |
| Reputação | recuperação ×3 (≈ 200 % por ano, a janela mostra 100 %); **nenhum** ganho imediato | `towns.script.tl:197`, `town_util.tl:834-843` |
| Habitantes | suas linhas naquele município contam como metade do custo quando os habitantes escolhem como viajar | `marketing_campaign_tool.script.tl:137`, `towns.script.tl:500-522` |

```engine
O script conta 360 segundos de tempo de jogo por nível (120 com campanha), com um mês de 30 dias de 4 segundos. A recuperação segue o tempo de jogo: com um calendário mais lento, um ano do calendário dura mais, então volta mais por ano mostrado. O quanto o custo de linha pela metade leva os habitantes às suas linhas é decidido pela escolha de rota do motor.
```

## Bom saber

- Olhe a dica de construção: se ela mostrar **Reputação: −x %**, um túnel ou um traçado mais suave muitas vezes custa menos que a reputação.
- Nunca deixe cortada uma estrada principal entre dois municípios: cada uma vale −33 % na hora, e três cortes param o município.
- Uma campanha de marketing com a reputação cheia só ajuda suas linhas, não a avaliação. Lance-a logo depois de grandes obras, quando a recuperação tem algo a recuperar.
- O bônus **Recuperação da Reputação** do módulo grande da sede (+1 %) aparece na aba Bônus, mas nos scripts só muda um valor que nenhuma avaliação lê (`hq_module_l.module.lua:171`, `towns.script.tl:230`, `town_util.tl:746`, `town_util.tl:774`).
- A conquista **Vexame** pede um município cuja reputação caia abaixo de 1 % (`achievements.script.tl:295-301`).

```check
official: "Reputation reflects how the town and surrounding nature are treated. Landscaping, removing town buildings and breaking main connections to other towns can lower it, while celebrations and marketing campaigns can improve it. Reputation lost by removing trees can be recovered by planting new ones." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: As mesmas causas, mais rochas removidas, túneis, o terreno de trilhos e estradas e subsídios fracassados. Cada conexão principal cortada ou longa demais custa 1/3 na hora; três param o município. A recuperação é de cerca de 67 % por ano sozinha e de cerca de 200 % com uma campanha de marketing, o dobro do que mostra a janela (33 % e 100 %); a campanha não dá nada na hora. Plantar árvores só anula a perda por árvores. O bônus Recuperação da Reputação da sede não tem efeito nos scripts.
result: differs
```
