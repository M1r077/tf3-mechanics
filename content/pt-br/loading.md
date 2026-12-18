---
title: Velocidade de carga e descarga
summary: O que faz um veículo carregar rápido ou devagar em uma parada: o veículo, as seções da plataforma e o estoque que entrega ou recebe a carga.
domain: stations
official: gamemanual:management:linesvehicles#loading_speed
status: verified
updated: 2026-12-17
game: 40464
fact: ×2 | seção de plataforma especializada
fact: ×0,25 | seção errada ou trem longo demais
fact: ×4 | melhor caso: plataforma e armazém especializados
---

O tempo que um veículo passa carregando ou descarregando é a sua própria velocidade de carregamento multiplicada por dois fatores: um da **plataforma** e um do **estoque** do outro lado (armazém, indústria, município).

```diagram loading_factors
```

## 1. O veículo

Cada veículo tem uma velocidade de carregamento base, mostrada na Loja de Veículos e na janela do veículo ("2.0x"). Tudo o que vem abaixo multiplica esse valor.

## 2. O fator da plataforma

Para o jogo, uma plataforma não é uma fileira de módulos: é uma **lista de seções, uma por classe de carga**, com os comprimentos de todos os módulos daquela classe somados.

```diagram loading_sections
```

| Vagões… | Fator | Fonte |
|---|---|---|
| em uma seção da sua classe (vagões a granel, seção a granel) | **×2** | `modular_station.script.lua:1042` |
| em uma seção universal | ×1 | `modular_station.script.lua:1042` |
| sem nenhuma seção da sua classe na plataforma | **×0,25** (constante da dica de carregamento; o fator em si é aplicado pelo motor) | `cargo_react_util.tl:61` |
| além do comprimento da plataforma (trem longo demais) | **×0,25** (constante da dica de carregamento; o fator em si é aplicado pelo motor) | `cargo_react_util.tl:62` |

- O fator é uma **mistura pela fração do trem**: se 3/4 dos vagões combinam e 1/4 não, o fator é ¾ × 2 + ¼ × 0,25 ≈ ×1,56 (`cargo_react_util.tl:64-71`, a mesma divisão que o jogo mostra como "Terminal Parcialmente Especializado").
- **Onde** os vagões param na plataforma não importa, só os comprimentos somados (medido no jogo).
- Rodovias: terminais de caminhão especializados dão ×2 (`modular_terminal.script.lua:2957`); as pequenas paradas de rua são sempre ×1 (`small_stops.script.lua:19`).
- Plataformas de passageiros são ×1.

## 3. O fator do estoque

Na descarga, cada unidade vai para um destinatário: um módulo de armazém, uma indústria ou um prédio do município. O estoque do destinatário tem o seu próprio fator.

| Destinatário | Fator | Fonte |
|---|---|---|
| módulo de armazém **especializado** (líquidos, a granel, plataforma, mercadorias) | **×2** | `modules.script.lua:120`, `warehouse.script.lua:300-318` |
| armazém **universal** | ×1 | `warehouse.script.lua:274-288` |
| indústria | ×1 | medido no jogo |

- Todo módulo de armazém pede ×2, mas os módulos universais só aumentam a capacidade de **um estoque universal compartilhado**, que é criado com ×1. Só os módulos especializados têm estoque próprio com ×2.
- A dica do jogo chama esse fator de "Armazém especializado: +100%" (`cargo_react_util.tl:52-55`).
- Durante uma mesma descarga o jogo atende os destinatários **em rodízio**: por isso a velocidade muda enquanto o trem descarrega quando parte da carga vai para um armazém e parte para uma indústria (medido no jogo).

```engine
Qual destinatário recebe cada unidade, e a multiplicação final, são decididos no motor. Os fatores acima são os dados que os scripts entregam a ele; o resultado foi conferido com os valores que o motor expõe (sonda do [Detalhes das plataformas (Platform Details)](https://mod.io/g/transportfever3/m/platform-details), outubro de 2026).
```

## O que o jogo mostra

- O indicador de carregamento aparece como **acelerado** acima de ×1,5 e como **lento** abaixo de ×0,75 (`cargo_react_util.tl:120-123`).
- Passe o mouse sobre ele: a dica lista "Terminal Especializado", "As especializações não correspondem", "Terminal pequeno demais" e "Armazém especializado", cada um com a sua porcentagem (`cargo_react_util.tl:77-100`).

## Exemplo

Um trem de 8 vagões a granel, com 160 m, descarregando carvão.

| Estação | Plataforma | Destinatário | Fator |
|---|---|---|---|
| plataforma universal de 160 m | ×1 | usina siderúrgica | **×1** |
| plataforma a granel de 160 m | ×2 | usina siderúrgica | **×2** |
| plataforma a granel de 160 m | ×2 | armazém a granel especializado | **×4** |
| plataforma a granel de 160 m | ×2 | armazém universal | **×2** |
| plataforma universal de 120 m (trem 40 m longo demais) | ¾ × 1 + ¼ × 0,25 ≈ ×0,81 | usina siderúrgica | **×0,81** |

## Onde a carga é descarregada

Cada parada de uma linha tem uma lista **Volume**, na janela "Filtro de Cargas" da parada. Na parada, o veículo mantém a bordo a carga dessa lista; o resto é descarregado em qualquer estoque da área de cobertura que o aceite, armazéns incluídos (medido no jogo).

- É assim que um trem acaba se esvaziando num armazém no meio da linha. No jogo: numa parada ao lado de um armazém, com só plástico na lista, as ferramentas a bordo foram para o armazém, embora ele estivesse quase cheio.
- Uma plataforma de passageiros não transfere carga: ali a carga fica a bordo (medido no jogo).
- Para manter a carga a bordo, adicione-a à lista Volume dessa parada.

```tip
**A carga some numa parada ao lado de um armazém? Adicione-a à lista Volume dessa parada.** Tudo o que não está na lista é descarregado em um estoque ao alcance, e o armazém não paga nada.
```

| Opção de "Filtro de Cargas" | O que faz | Fonte |
|---|---|---|
| "Forçar descarregamento de todas as cargas na chegada" | dica: "Descarregar a carga mesmo se os estoques estiverem cheios"; a carga que não cabe é destruída: o jogo indica a estação como destino, e uma estação nunca consome carga (medido no jogo). Desligada numa parada nova. | `cargofilter_window.tl:820`, `line_util.tl:489` |
| "Destruir cargas na chegada quando a configuração mudar" | descarrega ou destrói a carga a bordo quando há carga esperando nesta parada para outra configuração de carregamento do veículo; qual das duas coisas acontece é o motor que decide | `cargofilter_window.tl:830` |
| "Substituir com carga mais nova, se disponível" | destrói a carga que voltou à parada onde foi carregada, quando há carga mais nova do mesmo tipo esperando | `cargofilter_window.tl:841` |

## Várias cargas na mesma linha

- A lista Volume de uma parada é um sim/não por tipo de carga, **sem ordem**: o jogador não pode definir qual carga é carregada primeiro. Os ícones são apenas desenhados na ordem de cargas do jogo (`line_util.tl:484-488`, `line_util.tl:519`, `cargofilter_window.tl:634-646`).
- Um vagão ou caminhão que leva várias cargas tem, por compartimento, várias **configurações de carga**; a capacidade do compartimento é a maior delas, não a soma (`model_metadata_util.lua:682-733`, `vehicle_metadata_util.lua:27-37`). Por isso ele leva uma delas de cada vez.
- Veículos novos têm a escolha automática de configuração ligada em todos os compartimentos (`vehicle_react_util.tl:340`), e o jogo não tem janela para escolher à mão a carga de um veículo.
- Passageiros e carga podem dividir uma linha: os scripts nunca recusam carga numa parada por ela também receber passageiros (`line_util.tl:1639-1644`). A carga só é retirada de uma parada cujo terminal não pode carregar nem descarregar carga (`line_util.tl:633-659`).
- Com várias cargas, **Carga Completa (Qualquer)** e **Carga Completa (Tudo)** se comportam de forma diferente: veja [Configurações de partida: carga completa, Nível de Preenchimento e tempos de parada](departure.html).
- Quando a configuração não serve, o jogo mostra uma notificação **Line Issue**, por exemplo "No Vehicle on the Line Can Transport Cargo Type "{cargoType}"" (nenhum veículo da linha pode transportar essa carga) (`line_issue.script.tl:60-69`, `line_issue.script.tl:166-172`).

```engine
A ordem em que várias cargas são carregadas, como um estoque compartilhado é dividido entre os veículos que esperam e como um veículo escolhe a sua configuração de carga são decididos pelo motor.
```

## A configuração automática

Enquanto ninguém salvar uma mudança na janela "Filtro de Cargas" de uma parada, o que a desliga de vez nessa linha (`line_util.tl:956-959`, `cargofilter_window.tl:530`), o próprio jogo preenche as listas Volume cada vez que a linha é criada, uma parada é adicionada ou removida, as paradas são reordenadas ou um ponto de passagem é adicionado (`manager_window.tl:6960`, `:6786`, `:6845`, `:6879`, `:6963`). Mover uma parada para outra estação ou plataforma, e remover ou mover um ponto de passagem, não a executam (`manager_window.tl:7099-7116`, `manager_window.tl:7216-7240`).

- Ela recomeça de listas vazias. Os passageiros só ficam quando pelo menos 2 paradas aceitam passageiros e a linha liga pessoas de verdade: uma parada com área de cobertura, ou moradias de um lado e locais de trabalho do outro (`line_util.tl:700-751`, `line_util.tl:965-969`).
- Produtores e consumidores são as indústrias e os edifícios urbanos. Um armazém só entra onde falta um: ele é a **fonte** de uma carga de que um consumidor da linha precisa mas que nada na linha produz, e o **destino** de uma carga produzida na linha que nada na linha consome (`line_util.tl:753-786`). Quando um módulo especializado não tem vagas livres para os dois, sai primeiro a carga de reforço, depois o destino (`line_util.tl:842-865`).
- Uma parada carrega uma carga quando outra parada da linha a aceita, e a carga continua na lista de carregamento das paradas seguintes até a primeira que a aceita, então ela não é descarregada no caminho (`line_util.tl:893-911`, `line_util.tl:926-954`). Um armazém no trajeto não pega mais a carga destinada a uma indústria mais adiante. Se nada combina, cada parada carrega o que produz (`line_util.tl:913-924`).
- Assim que um filtro é mudado à mão, a linha fica marcada como personalizada (`cargofilter_window.tl:530`) e a configuração automática nunca mais mexe nela, nem quando paradas são adicionadas depois (`line_util.tl:957`).

```engine
Os scripts só escrevem as listas Volume; a descarga em si é feita pelo motor. A regra acima (o que não está na lista é descarregado em qualquer estoque que o aceite) foi observada no jogo com [Platform Details](https://mod.io/g/transportfever3/m/platform-details), novembro de 2026.
```

## Bom saber

- Estações dentro de uma indústria são sempre especializadas na carga de que a indústria precisa (wiki oficial).
- Módulos de armazém especializados também congelam o prazo de entrega da carga que guardam (wiki oficial); um armazém universal não.
- O [Detalhes das plataformas (Platform Details)](https://mod.io/g/transportfever3/m/platform-details) mostra os dois fatores de cada veículo na plataforma e para onde foi a carga descarregada.

```check
official: "Loading speed is also influenced by the vehicle's specialization, the terminal's specialization and where applicable, a warehouse's specialization." Armazéns especializados "enable faster loading / unloading speeds". ([Lines and Vehicles](https://wiki.transportfever3.com/doku.php?id=gamemanual:management:linesvehicles), [Warehouses](https://wiki.transportfever3.com/doku.php?id=gamemanual:infrastructure:warehouses))
scripts: Seção especializada ×2, universal ×1, nenhuma seção compatível ×0,25, além da plataforma ×0,25, misturados pela fração do trem; módulo de armazém especializado ×2, armazém universal ×1.
result: refines
```
