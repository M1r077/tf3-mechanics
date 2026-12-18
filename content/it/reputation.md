---
title: Reputazione delle cittadine
summary: Cosa abbassa la valutazione Reputazione di una cittadina, quanto in fretta torna, cosa fanno davvero celebrazioni e campagne marketing, e perché una strada interrotta tra due cittadine costa così tanto.
domain: towns
official: gamemanual:simulation:towns
status: verified
updated: 2026-12-17
game: 40464
fact: −33 % | per ogni collegamento principale interrotto verso un'altra cittadina
fact: ≈ 67 % | recuperato all'anno a velocità calendario ×1 (≈ 200 % durante una campagna marketing); la finestra della cittadina mostra 33 % e 100 %
fact: 0,25 % | per ogni albero adulto rimosso vicino alla cittadina
fact: 20 M m³ | di lavori sul terreno costano tutta la reputazione
---

La **Reputazione** è una delle sei valutazioni della finestra della cittadina, e l'Autorità cittadina prende la **più bassa** (vedi [Crescita delle cittadine](towns.html)). Parte dal 100 % e scende solo per ciò che **tu** costruisci o manchi: lavori sul terreno, alberi e rocce rimossi, edifici della cittadina demoliti, commesse non completate e collegamenti principali interrotti. Il tempo, le celebrazioni e le campagne marketing la fanno risalire.

```diagram rep_recovery
```

## Cosa la abbassa

Ogni costruzione che confermi viene controllata prima di essere applicata; il costo va alla cittadina interessata (`towns.script.tl:347-376`, `town_util.tl:980-998`). Contano solo le tue costruzioni, e nell'editor di mappe non conta nulla (`town_util.tl:996-998`, `towns.script.tl:298`, `towns.script.tl:347`).

| Motivo nella finestra della cittadina | Cosa costa reputazione | Fonte |
|---|---|---|
| **Alberi rimossi** | 0,25 % per albero, × il fattore di distanza dalla cittadina più vicina, × la dimensione dell'albero (gli alberi piccoli contano meno) | `town_util.tl:1062-1068`, `town_authority_config.res.lua:5`, `model_metadata_util.lua:655-680` |
| **Rocce rimosse** | 0,25 % per roccia, × il fattore di distanza | `town_util.tl:1066-1067`, `town_util.tl:802-803` |
| **Progettazione paesaggi** | 0,000005 % per m³ di terreno alzato **o** abbassato: 20 milioni di m³ = 100 %. Conta anche il terreno modellato da binari, strade ed edifici (ridotto a partire da 10.000 m², fino alla metà da 50.000 m²) a 0,000025 % per m³ (4 milioni di m³ = 100 %), e il volume netto dei nuovi tunnel | `town_authority_config.res.lua:7-10`, `town_util.tl:1163-1187`, `town_util.tl:1321-1354` |
| **Edifici demoliti** | 100 % per il 40,5 % della capacità di un distretto rimossa (abitazioni, negozi o posti di lavoro di quella cittadina) | `town_authority_config.res.lua:6`, `town_util.tl:1083-1102` |
| **Commessa non completata** | Fornitura urbana: una penalità estratta a caso, la perdita di reputazione (dal 10 % fino al 60–90 % secondo il rischio) o una multa; sempre la perdita di reputazione se non è prevista una multa. Collegamento urbano: 10–100 % × il fattore di distanza, in **entrambe** le cittadine (vedi [Commesse](subsidies.html)) | `deliver_cargo_town.script.tl:208-216`, `deliver_cargo_town.script.tl:215-217`, `deliver_cargo_town.script.tl:231`, `deliver_passengers.script.tl:120-121`, `towns.script.tl:426-427` |
| **Collegamenti principali interrotti** | **1/3** per ogni altra cittadina il cui collegamento principale è interrotto o troppo lungo | `town_util.tl:310-328`, `town_util.tl:1526` |

- Ogni motivo ha un tetto del 100 % (`town_util.tl:1529-1538`).
- Mentre costruisci, il tooltip mostra **Reputazione: −x %**, con il numero di cittadine colpite se sono più di una (`proposal_strings.script.tl:10-51`). Conta il costo partendo da una valutazione piena.
- Piantare alberi o posare rocce annulla solo **Alberi rimossi** o **Rocce rimosse**, con lo stesso 0,25 % ciascuno. Non fa nulla per gli altri motivi, né a reputazione piena (`town_util.tl:1146-1156`, `town_util.tl:1548-1559`).
- L'impostazione Reputazione di una nuova partita è **Mai** o **Sì** (Sì in ogni preimpostazione). Mai significa valutazione piena, sempre (`difficulty_util.tl:44`, `difficulty_util.tl:110`, `town_util.tl:330-333`).
- **Dalla 40464**, una cittadina con lo sviluppo disattivato (sandbox **Attiva sviluppo cittadina**, o una missione) ignora questi eventi: la sua reputazione non scende né sale. Una valutazione Pessima non disattiva lo sviluppo (`towns.script.tl:359`, `towns.script.tl:416`, `town_eow.script.tl:1037-1038`, `town_development.tl:7-8`).

```engine
Quanto in fretta cala il fattore di distanza tra una cittadina e un albero rimosso, quale volume di terreno riceve ogni cittadina, gli alberi rimossi automaticamente da un binario o una strada, e quali strade contano come collegamento principale di una cittadina (e quando un viaggio è «troppo lungo») sono valori del motore (getImpactFromDistance, getTerrainBrushVolumeImpact, getTerrainAlignmentImpact, getAutoRemovalEntityImpact, getTownProblems).
```

## Collegamenti principali interrotti

Un collegamento principale conta come interrotto quando il gioco segnala **Il collegamento stradale tra le città è stato interrotto** o **Il tempo di viaggio tra le città è troppo lungo** (`town_util.tl:312-314`, `town_warning.script.tl:7-22`). Ogni altra cittadina coinvolta costa 1/3, e la valutazione lo mostra **subito** (`town_util.tl:335-337`):

| Collegamenti interrotti | Reputazione al massimo | Valutazione | Fonte |
|---|---|---|---|
| 1 | 67 % | Ottima | `town_util.tl:901-903` |
| 2 | 33 % | Mediocre | `town_util.tl:901-903` |
| 3 | 0 % | Pessima: la cittadina smette di crescere | `town_util.tl:548-574` |

- Finché l'interruzione dura, la penalità viene scritta anche nel punteggio salvato, passo dopo passo, nell'arco di 3 mesi (`towns.script.tl:208-216`). Dopo aver riparato la strada, quella parte salvata torna solo alla velocità normale di recupero: un'interruzione lunga continua a costare reputazione per un po'.
- 67 % è proprio al limite di Ottima: qualsiasi altra piccola perdita porta la cittadina a Buona.

```tip scripts
**Costruisci la nuova strada prima di togliere la vecchia.** Ogni collegamento principale interrotto costa subito un terzo della reputazione, e più dura l'interruzione, più lungo è il recupero.
```

## Come torna

- **Da sola**: un livello (1/6) ogni 3 mesi di tempo di gioco (360 s), ogni mese (120 s) durante una campagna marketing (`towns.script.tl:192-206`). A velocità calendario ×1 sono circa **67 %** all'anno, **200 %** con una campagna: da 0 % al massimo in circa 1,5 anni. La finestra della cittadina mostra **Recupero annuale** 33 % e 100 %: testi fissi, metà della velocità reale (`town_react_util.tl:1067`). Misurato su una cittadina di prova: un livello ogni 358 s, ogni 120 s con una campagna.
- Il recupero ripartisce il guadagno su tutti i motivi; non supera mai i collegamenti ancora interrotti (`town_util.tl:1567-1605`).
- Le **celebrazioni** aggiungono **+50 %** per il primo passeggero che sale su una tua linea in una cittadina, +50 % per il primo carico consegnato a una cittadina, +50 % a ogni salita di livello della cittadina, e +20 % alla cittadina più vicina per il primo carico consegnato a ogni industria (`celebrations.script.tl:181-273`). Il messaggio termina allora con **Reputazione insediamento migliorata.** o **Reputazione … migliorata.** (`celebration_react_util.tl:63-75`). Contano solo se la reputazione è sotto quanto permettono ancora i collegamenti principali interrotti (piena meno 1/3 per collegamento interrotto) e l'impostazione Reputazione è su Sì, e non nelle missioni della campagna (`celebrations.script.tl:79-93`, `celebrations.script.tl:140-142`).
- **Fornitura urbana** dà all'accettazione un anticipo in denaro oppure da +5 % a +20 % × il fattore di rischio, estratto a caso (`deliver_cargo_town.script.tl:203-206`, `deliver_cargo_town.script.tl:226-228`). Come ogni guadagno, toglie solo perdite esistenti (`towns.script.tl:418-424`).

## Campagna marketing

| Cosa | Valore | Fonte |
|---|---|---|
| Prezzo | 10 M × fattore dell'anno: 4 M nel 1900 fino a 25 M nel 2020, arrotondato a 1 M | `marketing_campaign_tool.script.tl:9-14` |
| Richiede | un permesso dei vantaggi dell'azienda | `marketing_campaign_tool.script.tl:83-95`, `company.script.tl:417-424` |
| Durata | un anno | `marketing_campaign_tool.script.tl:136` |
| Reputazione | recupero ×3 (≈ 200 % all'anno, la finestra mostra 100 %); **nessun** guadagno immediato | `towns.script.tl:197`, `town_util.tl:834-843` |
| Residenti | le tue linee in quella cittadina contano come costose la metà quando i residenti scelgono come spostarsi | `marketing_campaign_tool.script.tl:137`, `towns.script.tl:500-522` |

```engine
Lo script conta 360 secondi di tempo di gioco per livello (120 con una campagna), con un mese di 30 giorni da 4 secondi. Il recupero segue il tempo di gioco: con un calendario più lento un anno del calendario dura di più, quindi torna di più per anno mostrato. Quanto il costo di linea dimezzato porti i residenti verso le tue linee lo decide la scelta del percorso del motore.
```

## Buono a sapersi

- Guarda il tooltip di costruzione: se mostra **Reputazione: −x %**, un tunnel o un tracciato più dolce spesso costa meno della reputazione.
- Non lasciare mai interrotta una strada principale tra due cittadine: ognuna vale −33 % subito, e tre interruzioni fermano la cittadina.
- Una campagna marketing a reputazione piena aiuta solo le tue linee, non la valutazione. Lanciala subito dopo grandi lavori, quando il recupero ha qualcosa da recuperare.
- Il bonus **Recupero reputazione** del modulo grande della sede centrale (+1 %) compare nella scheda Bonus, ma negli script cambia solo un valore che nessuna valutazione legge (`hq_module_l.module.lua:171`, `towns.script.tl:230`, `town_util.tl:746`, `town_util.tl:774`).
- L'obiettivo **Non è colpa mia** chiede una cittadina la cui reputazione scende sotto l'1 % (`achievements.script.tl:295-301`).

```check
official: "Reputation reflects how the town and surrounding nature are treated. Landscaping, removing town buildings and breaking main connections to other towns can lower it, while celebrations and marketing campaigns can improve it. Reputation lost by removing trees can be recovered by planting new ones." ([Towns](https://wiki.transportfever3.com/doku.php?id=gamemanual:simulation:towns))
scripts: Le stesse cause, più rocce rimosse, tunnel, il terreno di binari e strade e le commesse non completate. Ogni collegamento principale interrotto o troppo lungo costa 1/3 subito; tre fermano la cittadina. Il recupero è di circa 67 % all'anno da solo e di circa 200 % con una campagna marketing, il doppio di quanto mostra la finestra (33 % e 100 %); la campagna non dà nulla subito. Piantare alberi annulla solo la perdita dovuta agli alberi. Il bonus Recupero reputazione della sede centrale non ha effetto negli script.
result: differs
```
