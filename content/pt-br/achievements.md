---
title: Conquistas
summary: O que o script do jogo verifica para cada conquista do Jogo Livre e quando, quais contam só veículos, cargas e animais do jogo base, e quais verificações ficam com o motor.
domain: achievements
official: gamemanual:gamemodes:achievements
status: verified
updated: 2026-12-17
game: 40464
fact: 17 | conquistas desbloqueadas pelo próprio script do jogo
fact: 500 m | altura do primeiro vagão de um trem numa parada para Chegada ao Topo
fact: < 1 % | reputação do município para Vexame
fact: 10 | marcos que precisam ter o mesmo município mais próximo para Centralização
---

A wiki oficial lista 41 conquistas. O script do jogo (`achievements.script.tl`) desbloqueia **17** delas sozinho e alimenta **9 contadores entre jogos**; as outras (campanha, clima, tamanho do município, armazém, juros, boosters, carros, 1900-2000, vapor nos anos 2000) são verificadas em outro lugar, pelo motor ou pela plataforma. Cada verificação primeiro pergunta ao motor se a conquista ainda pode ser desbloqueada; se mods ou configurações a bloqueiam é decidido lá (`achievements.script.tl:714`, `achievements.script.tl:592`).

## Conquistas verificadas pelo script

| Conquista | O que o script verifica | Fonte |
|---|---|---|
| **Pacote Entregue** | um item de carga chega ao destino | `achievements.script.tl:255-259`, `achievements.script.tl:714-718` |
| **Em Nome do Povo** | um subsídio concluído | `achievements.script.tl:275-278`, `achievements.script.tl:720-724` |
| **Sequência de Subsídios** | 10 subsídios concluídos sem nenhum fracassado entre eles; um subsídio fracassado zera a contagem | `achievements.script.tl:277-283`, `achievements.script.tl:726-730` |
| **Protegendo o Município** | a avaliação de entregas de um município passa a **Excelente** | `achievements.script.tl:304-310`, `towns.script.tl:108-111`, `achievements.script.tl:732-736` |
| **Desenvolvimento Urbano** | um município sobe de nível | `achievements.script.tl:287-289`, `town_growth.script.tl:92` |
| **Demanda em Ascensão** | um município ganha demanda por um novo tipo de carga | `achievements.script.tl:291-293`, `achievements.script.tl:750-754` |
| **Vexame** | a Reputação de um município **cai** para menos de **1 %** | `achievements.script.tl:295-301`, `towns.script.tl:111-114` |
| **Promoção** | a empresa sobe de nível | `achievements.script.tl:314-316`, `achievements.script.tl:762-766` |
| **Degraus da Carreira** | a empresa chega ao nível mais alto | `achievements.script.tl:318-324`, `achievements.script.tl:768-772` |
| **Paisagismo Perfeito** | você coloca árvores, e só árvores, numa construção (nada removido, não por reflorestamento) | `achievements.script.tl:413-444` |
| **Perfeccionismo** | a mesma estação é demolida, reconstruída, demolida e reconstruída, nessa ordem, sem outra estação construída ou removida entre elas | `achievements.script.tl:338-384`, `achievements.script.tl:776-792` |
| **Centralização** | pelo menos 10 marcos, incluindo a sua sede, têm o mesmo município mais próximo | `achievements.script.tl:355-363`, `achievements.script.tl:386-406`, `achievements.script.tl:449-477`, `achievements.script.tl:795-811` |
| **Chegada ao Topo** | um dos seus trens chega a uma parada com o primeiro vagão acima de **500 m** | `achievements.script.tl:489-499`, `achievements.script.tl:813-817` |
| **Offshore** | um dos seus helicópteros chega a uma parada de uma plataforma de petróleo | `achievements.script.tl:502-532`, `achievements.script.tl:819-823` |
| **Frota Patrimonial** | todos os modelos de navio do jogo base estão rodando ao mesmo tempo nas suas linhas de navio | `achievements.script.tl:825-866` |
| **Contato do Terceiro Grau** | você clica num OVNI | `achievements.script.tl:883-896` |
| **Tempo Marcado** | você muda a hora do dia manualmente | `achievements.script.tl:929-934` |

- **Perfeccionismo** só conta uma construção que adiciona ou remove uma estação inteira: adicionar uma plataforma ou um módulo a uma estação não conta (`achievements.script.tl:335-336`).
- **Centralização** conta cada marco quando ele fica pronto, para o município mais próximo dele naquele momento; um marco demolido sai da contagem, e a sede passa para o novo município mais próximo quando você a amplia (`achievements.script.tl:466`, `achievements.script.tl:355-363`, `achievements.script.tl:386-406`). A verificação ocorre a cada mudança na contagem de um município, então um que já tinha 10 ou mais também desbloqueia (`achievements.script.tl:806`).
- **Frota Patrimonial** só é verificada quando um modelo de navio que nunca parou antes chega a uma parada; ela olha os veículos das suas linhas de navio, não os navios no depósito (`achievements.script.tl:826`, `achievements.script.tl:840-856`).
- **Vexame** exige a Reputação, não outra avaliação: veja [Reputação dos municípios](reputation.html).

```tip scripts
Chegada ao Topo verifica a altura do primeiro vagão quando o trem para, não a altura do prédio da estação. Construa a estação numa montanha acima de 500 m e faça um trem chegar lá.
```

## Contadores entre jogos

Estes continuam de um jogo para outro (a plataforma os guarda). O script só envia o que mudou desde a última verificação.

| Contador | Conquista | O que conta | Fonte |
|---|---|---|---|
| Comprimento de vias | **Ao Redor do Mundo** | o crescimento do comprimento total do registro (em km); nada é descontado quando você remove | `achievements.script.tl:593-605` |
| População | **População Global** | o crescimento da população do mapa, a partir da população quando o jogo foi carregado | `achievements.script.tl:594`, `achievements.script.tl:607-615` |
| Passageiros | **Pioneirismo em Viagens** | passageiros que terminaram uma viagem numa das suas linhas | `achievements.script.tl:270-272`, `achievements.script.tl:617-623` |
| Carga | **Pioneirismo em Cargas** | itens de carga entregues | `achievements.script.tl:625-631` |
| Climas | **Magnata dos Magnatas** | o clima do mapa, quando a empresa chega ao nível mais alto nele | `achievements.script.tl:633-649` |
| Receita | **Dinheiro Maligno** | sua receita somada, em bilhões | `achievements.script.tl:236-238`, `achievements.script.tl:651-672` |
| Tipos de carga | **Mestre das Vendas** | cada tipo de carga do jogo base entregue uma vez | `achievements.script.tl:20-22`, `achievements.script.tl:230-232`, `achievements.script.tl:674-689` |
| Veículos | **Conhecimento é Tudo** | cada modelo de veículo do jogo base que chega a uma parada uma vez | `achievements.script.tl:16-18`, `achievements.script.tl:469-481`, `achievements.script.tl:691-707` |
| Animais | **Amor aos Animais** | cada animal do jogo base em que você clica uma vez | `achievements.script.tl:24-26`, `achievements.script.tl:809-834` |

- Veículos, cargas e animais de mods nunca contam para esses contadores: só arquivos do jogo base (`::/vehicle`, `::/cargos`, `::/animal`) são considerados (`achievements.script.tl:16-26`).
- Para Conhecimento é Tudo um veículo precisa **chegar a uma parada** de uma linha; comprá-lo não basta.

```engine
Se uma conquista ainda pode ser desbloqueada (isAchievementUnlockable), se os contadores estão desligados (areStatsDisabled), as metas de cada contador e as 24 conquistas fora do script ficam a cargo do motor e da plataforma. A wiki oficial diz que as conquistas geralmente ficam indisponíveis com mods não cosméticos ou com configurações de jogo diferentes dos valores padrão.
```

## Mods e conquistas

Usar mods **não** desliga as conquistas por si só. Duas coisas decidem: se cada mod ativo está marcado como **cosmético**, e se as configurações de jogo continuam nos valores padrão.

- Todo mod tem uma flag `cosmetic` no seu `mod.json`. A própria documentação da API do jogo (pasta `api/tealdef`, campo `ModDesc.cosmetic`) diz: "If the mod is purely cosmetic, cosmetic mods still allow achievement from being earned while playing" (se o mod é puramente cosmético, ainda é possível ganhar conquistas).
- As DLCs oficiais e as missões da campanha também são mods, e todas estão marcadas como cosméticas (`dlcs/*/mod.json`, `mods/release/urbangames_campaign*/mod.json`).
- Na página de novo jogo e na página de carregar jogo, o jogo verifica se a lista de mods ativos ainda permite conquistas (`new_game_or_map_settings_page.tl:907-912`, `savegame_react_util.tl:1201-1203`). Se não, um rótulo amarelo ao lado da dificuldade mostra **"Achievements cannot be earned (…)."** (conquistas não podem ser ganhas), com o motivo entre parênteses: **added mods** (mods adicionados), **created with mods** (criado com mods, a flag abaixo) ou **foreign savegame** (jogo salvo de outro usuário) (`savegame_react_util.tl:923-969`).
- Cada jogo salvo também guarda sua própria flag (`achievementsEarnable`). Se ela estiver desligada, a página de carregar também mostra esse rótulo amarelo, sejam quais forem os mods que você escolher agora (`savegame_react_util.tl:934-935`). Só um mod que força as conquistas de volta é verificado de novo (`savegame_react_util.tl:938-939`).
- As configurações de jogo (dificuldade e os outros parâmetros do jogo) são um segundo motivo: com valores diferentes dos padrão, a dificuldade aparece como **Custom** (personalizada) (`difficulty_util.tl:201-229`) e, segundo a wiki oficial, as conquistas ficam indisponíveis.

Então um jogo só com mods cosméticos e configurações padrão ainda pode ganhar conquistas. Um único mod não cosmético, ou configurações diferentes dos valores padrão, basta para bloqueá-las, e um jogo salvo que foi bloqueado uma vez continua bloqueado.

```engine
Quais configurações exatamente contam como "diferentes dos valores padrão", e quando a flag do jogo salvo é definida, é decidido pelo motor: não está nos arquivos legíveis.
```

```tip scripts
A regra do próprio jogo é clara: conquistas só têm valor quando todos jogam pelas mesmas regras; senão, qual é a graça? Uma conquista ganha burlando as regras não é de verdade uma conquista. Os scripts as bloqueiam assim que um mod não cosmético está ativo, e um jogo salvo continua bloqueado se já foi bloqueado uma vez. Você não precisa conferir cada mod: se o rótulo amarelo ao lado da dificuldade aparece, as conquistas estão desligadas; se não aparece, elas valem. Um bom jeito de jogar: ganhe as conquistas com as configurações padrão e só mods cosméticos, e use jogos livres ou sandbox separados para mods de jogabilidade e configurações personalizadas.
```

## Bom saber

- Cada conquista de "primeira vez" é comparada com a verificação anterior: ela precisa de um evento **novo** num jogo em que a conquista ainda está aberta; um subsídio ou nível antigo de um save não conta de novo (`achievements.script.tl:715`, `achievements.script.tl:869`).
- Seu nível, os subsídios e a Reputação são explicados em [Nível da empresa, vantagens e sede](company.html), [Subsídios](subsidies.html) e [Reputação dos municípios](reputation.html).

```check
official: "There are 41 achievements that can be earned by completing a certain task or reaching a specific goal." "Achievements are generally unavailable if non-cosmetic mods are used or the gameplay settings are deviating from standard values." ([Achievements](https://wiki.transportfever3.com/doku.php?id=gamemanual:gamemodes:achievements))
scripts: 17 conquistas e 9 contadores estão no script. Ele detalha os textos oficiais: Protegendo o Município significa a avaliação de entregas chegar a Excelente, Vexame uma Reputação abaixo de 1 %, Chegada ao Topo o primeiro vagão acima de 500 m, Perfeccionismo demolir-reconstruir-demolir-reconstruir a mesma estação, e Frota Patrimonial todos os modelos de navio do jogo base em linhas ao mesmo tempo. Só veículos, cargas e animais do jogo base contam para os contadores.
result: refines
```
