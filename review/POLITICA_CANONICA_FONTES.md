# Política canônica fundamentada — BAT 21 (15/11/2026)

**Ordem de autoridade:** (1) string inglesa real + seu contexto LBL1; (2) GLOSSARIO.txt já aprovado; (3) Nintendo oficial, especialmente Nintendo Brasil; (4) Fire Emblem Wiki, Serenes Forest e bases de dados de fã para identificar referentes; (5) Nintendo Blast e romhacking.net.br para estilo PT-BR. Nenhuma wiki pode sozinha obrigar que o nome de uma arma permaneça em inglês na tradução.

## Proteção automática (somente regressões)

Os seguintes nomes são atestados pela página brasileira da Nintendo em 17/09/2026: **Cai, Dietrich, Theodora, Leda, Balor, Fortuna, Dagsion, Dagda**.

- Fonte: https://www.nintendo.com/pt-br/whatsnew/fire-emblem-fortunes-weave-ja-esta-disponivel-encare-o-apocalipse-em-um-rpg-epico/
- Fonte: https://www.nintendo.com/pt-br/store/products/fire-emblem-fortunes-weave-switch-2/

Para esses oito nomes a trava só bloqueia uma CORREÇÃO nova quando: o inglês daquela entrada contém o nome como palavra isolada; o texto PT anterior já continha exatamente a grafia; e o texto proposto deixaria de contê-la. A fala anterior permanece intacta e a sugestão é marcada para revisão manual. Se o texto PT já divergia, gera apenas alerta: **não força correção**. Não se bloqueia a tradução de frases que não contêm o nome inglês.

As 17 regras anteriores do BAT20 (incluindo as três condicionais) são mantidas sem alteração: Answerer, Answerer's Cry, Obsidian, Moonstone, Dark Moonstone, Corundum, Mikaela Redblade, Supreme Arc, Rains of Palma, Ribeira Winds, Kalla's Bow, Bloodletting, Thoron Gauntlet, Smyrnos's Channels, Windstorm, Salamander e Arc. Os termos traduzidos que o glossário já aprovou, como **Arco de Kalla, Sangria, Manopla Thoron**, continuam sendo o alvo obrigatório, não o inglês. A grafia **parálogo** também permanece protegida.

## Referentes atestados por fontes comunitárias (glossário antigo tem prioridade)

- **Answerer** é uma arma do Dietrich; **Bloodletting** é sua arte de combate. Estes nomes ingleses atestam a identidade, não impõem a tradução. O glossário do projeto manteve Answerer e traduziu Bloodletting como Sangria.
  - https://fireemblemwiki.org/wiki/Answerer
  - https://fireemblemwiki.org/wiki/Bloodletting
- **Smyrnos's Channels** é um equipamento que concede a técnica **Thoron Gauntlet**; mantemos equipamento em inglês e técnica em PT-BR conforme glossário.
  - https://fireemblemwiki.org/wiki/Smyrnos%27s_Channels
- **Moonstone** é nome de equipamento (vihuela), não mineral genérico nesse contexto; uma ficha de item documenta o nome.
  - https://fe.mtwildwood.net/items/moonstone/
- **Obsidian** é o instrumento de Leda, segundo a página da personagem.
  - https://fireemblemwiki.org/wiki/Leda
- **Ribeira Winds** é um clã, atestado em análise especializada; mantém-se a grafia previamente aprovada.
  - https://serenesforest.net/
  - https://fireemblemwiki.org/wiki/Clan
- **Kalla's Bow** aparece no inventário de armas em inglês; a tradução **Arco de Kalla** é escolha EDITORIAL já aprovada, não forma oficial brasileira.
  - https://fireemblemwiki.org/wiki/List_of_weapons_in_Fire_Emblem:_Fortune%27s_Weave

## Apenas contexto — NÃO travar automaticamente

- **Heroic Games** e **Dagdan Empire** aparecem em inglês no marketing da Nintendo Brasil. Essa página também usa “Herois Games” em outra frase, portanto não constitui glossário PT-BR estável do jogo. Traduções como “Jogos Heroicos” e “Império de Dagdan” precisam de decisão editorial global antes de virarem regra.
- **Blaze Arts**, **Blaze Gauge**, **Burst** e **Blessings** aparecem em inglês na comunicação brasileira. Sem verificar sua classificação exata e a política PT-BR, não impor inglês ou português automaticamente.
- **Windstorm**, **Salamander** e **Arc** são homônimos de palavras comuns. Manter nome próprio quando o contexto identificar a entidade; traduzir quando for substantivo comum.
- **Rains of Palma**, **Corundum**, **Mikaela Redblade**, **Ribeira Winds**: manter regras já aprovadas; não expandir a grafia automaticamente com base em páginas comunitárias divergentes ou resumos pré-lançamento.
- Títulos de classe, arte, missão, facção e local que **não** constem do glossário continuam livres para tradução adequada e sujeitos à auditoria, não à troca automática.

## Oito domínios pesquisados e limites

1. **nintendo.com** — evidência oficial prioritária; página PT-BR consultada.
2. **fireemblemwiki.org** — armas, personagens, classes, missões; fonte comunitária detalhada, sujeita a revisões.
3. **serenesforest.net** — personagens, grupos e sistemas; algumas notícias antigas contêm traduções tentativas.
4. **fireemblem.fandom.com** — acesso bloqueado por robots.txt nesta pesquisa; NÃO utilizado para confirmar termos.
5. **fe.mtwildwood.net** — inventário de itens em inglês localizado, incluindo Moonstone; fã.
6. **fire-emblem-fortunes-weave.turam.dev** — enciclopédia de fã coreana; útil para identificar equipamento e categorias, mas não árbitro PT-BR.
7. **nintendoblast.com.br** — sem página específica verificável neste levantamento; não atribuir nomes canônicos.
8. **romhacking.net.br** — fórum de tradução, sem fonte específica validada para nomenclatura do jogo; útil para aspectos técnicos/estilísticos.

## Compatibilidade

**Não alteramos o GLOSSARIO.txt, os dois prompts, a lista dos oito domínios, o agrupamento, o nível Low nem a composição da chave de cache.** A nova trava roda somente quando o Codex já propôs uma alteração; decisões anteriores não são recalculadas. As saídas concluídas são reconhecidas pelo mesmo checkpoint; não há substituição cega, atualização em massa ou alteração automática de nomes.

O auditor local escreve CSVs apenas em `relatorios/TERMINOLOGIA_BAT21/`; não modifica .msbt.zst. É seguro executar sem tokens. Ao continuar Codex, BAT21 chama o mecanismo de backup BAT20 antes da primeira execução, preservando o mesmo backup e seu marcador. Nunca rodar BATs simultaneamente.

## Limitações

- O mecanismo protege a **presença da grafia** do nome; não pode decidir automaticamente referentes implícitos, apelidos, flexões ou diferenças entre falas.
- Com a opção conservadora, se a tradução anterior já estava incorreta, a trava apenas sinaliza; não substitui texto.
- Fontes oficiais brasileiras de marketing não garantem suporte a PT-BR dentro do jogo.
- Antes da versão final, será necessária auditoria transversal de termos, títulos e pendências; esta etapa não substitui os dois CRIVOs.
