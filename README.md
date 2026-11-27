# Fire Emblem: Fortune's Weave — Tradução PT-BR

### Brazilian Portuguese Fan Translation & Localization Project

**Tradução para português brasileiro | Brazilian Portuguese language patch | PT-BR**

Projeto independente de tradução, localização, revisão contextual e validação técnica de Fire Emblem: Fortune's Weave.

Independent Brazilian Portuguese fan translation, localization, contextual proofreading and technical validation project for Fire Emblem: Fortune's Weave.

[![Download](https://img.shields.io/badge/Download-PT--BR-009739?style=for-the-badge)](https://github.com/SEU_USUARIO/Fire-Emblem-Fortunes-Weave-PT-BR/releases)
![Language](https://img.shields.io/badge/Language-Brazilian%20Portuguese-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Release%20Candidate-orange?style=for-the-badge)

[Download / Baixar tradução](https://github.com/SEU_USUARIO/Fire-Emblem-Fortunes-Weave-PT-BR/releases) | [Reportar problemas / Report issues](https://github.com/SEU_USUARIO/Fire-Emblem-Fortunes-Weave-PT-BR/issues)

---

# Português Brasileiro

## Sobre o projeto

Este projeto tem como objetivo proporcionar uma experiência de Fire Emblem: Fortune's Weave em português brasileiro, preservando a fidelidade narrativa, a personalidade dos personagens, a terminologia da franquia e a compreensão das mecânicas de jogo.

O trabalho foi desenvolvido a partir de uma tradução-base, submetida a sucessivas camadas de revisão linguística, contextual e técnica.

A metodologia combina inteligência artificial, programação em Python, análise dos textos originais em inglês, bancos de referência, glossários, travas terminológicas, revisão de variantes e validação dos arquivos binários.

A proposta não consiste simplesmente em traduzir frases isoladas. O objetivo é contextualizar cada decisão editorial e preservar a experiência pretendida pelo texto original.

## Dimensão do projeto

| Indicador | Quantidade |
|---|---:|
| Arquivos MSBT.ZST no patch consolidado | 522 |
| Entradas de mensagens | 81.102 |
| Entradas textuais | 64.377 |
| Entradas técnicas sem conteúdo linguístico | 16.725 |
| Lotes históricos dos CRIVOS 1.0 a 4.0 | 39 |
| Alterações acumuladas nessas etapas | 1.934 |
| Entradas técnicas preservadas byte a byte | 16.725 |

As alterações acumuladas podem incluir mensagens modificadas em mais de uma etapa. Os números de inventário e validação estrutural não equivalem a uma garantia de perfeição linguística.

## Metodologia de revisão — CRIVOS CANÔNICOS

O projeto utiliza uma metodologia cumulativa denominada CRIVO CANÔNICO.

Cada etapa acrescenta critérios de controle de qualidade, preservando as decisões válidas das etapas anteriores.

### CRIVOS CANÔNICOS 1.0 e 2.0 — Fundamentação linguística e contextual

As primeiras etapas estabeleceram as diretrizes de tradução e revisão do projeto.

Entre os critérios utilizados estão:

- Comparação entre o original em inglês e o português brasileiro.
- Preservação do significado original.
- Correção de problemas gramaticais e semânticos.
- Identificação de personagens e referentes.
- Análise de falas anteriores e posteriores.
- Adequação do registro de linguagem.
- Preservação da personalidade dos personagens.
- Padronização de nomes, títulos e conceitos.
- Tratamento de gênero, singular e plural.
- Preservação de controles especiais.

A consolidação histórica dessas etapas registrou 737 alterações.

### CRIVO CANÔNICO 3.0 — Aprofundamento contextual e terminológico

A terceira etapa aprofundou a análise de traduções suspeitas e inconsistências encontradas no corpus.

A metodologia considera:

- Identidade do falante.
- Identidade do destinatário.
- Personagens mencionados.
- Relações hierárquicas e familiares.
- Contexto narrativo.
- Ambiguidades de gênero.
- Referências dinâmicas.
- Coerência entre arquivos.
- Glossários e bancos canônicos.
- Compatibilidade com decisões anteriores.

Foram organizados 15 lotes de revisão, resultando em 568 alterações consolidadas em relação à etapa anterior.

### CRIVO CANÔNICO 4.0 — Revisão residual e consolidação

A quarta etapa utilizou uma nova triagem do corpus textual para identificar possíveis problemas ainda existentes.

O BAT28 registrou cobertura de triagem das 64.377 entradas textuais, com 1.895 mensagens sinalizadas para investigação.

Os casos foram distribuídos em dez lotes, contemplando:

- Fidelidade semântica.
- Contexto narrativo.
- Naturalidade.
- Terminologia.
- Mecânicas de combate.
- Condições de ativação.
- Descrições de itens e habilidades.
- Variantes de gênero e número.
- Referências entre personagens.
- Preservação de elementos técnicos.

A consolidação incorporou 629 alterações em 249 arquivos.

A triagem integral não deve ser confundida com uma certificação humana ou uma revisão semântica independente e conclusiva de cada mensagem.

### CRIVO CANÔNICO 5.0 — Auditoria independente pré-publicação

A quinta etapa estabeleceu uma auditoria independente da versão consolidada, com o objetivo de identificar erros residuais, regressões e inconsistências entre arquivos.

A primeira execução confirmou:

- Integridade estrutural das 81.102 entradas.
- Presença dos 522 arquivos.
- Preservação das 16.725 entradas técnicas.
- Avaliação semântica dirigida de 199 mensagens.
- Identificação de seis problemas e cinco casos inconclusivos.
- Ausência de problemas críticos confirmados nessa amostra.

As verificações posteriores incluem consistência entre menus e tutoriais, descrições de habilidades e itens, localidades e controles dinâmicos.

### CRIVO CANÔNICO 5.2 — Revisão contínua e correção imediata

Esta etapa foi concebida para dar continuidade à revisão semântica em lotes, com aplicação de correções comprovadas e mecanismos de retomada.

O fluxo proposto é:

1. Leitura do original e da tradução.
2. Recuperação do contexto relevante.
3. Comparação das variantes.
4. Decisão individual.
5. Correção quando necessária.
6. Validação técnica.
7. Registro da alteração.
8. Salvamento do checkpoint.

A revisão semântica integral desta etapa ainda não está certificada como concluída.

O progresso é contabilizado separadamente da cobertura estrutural.

## Gênero, contexto e personalidade

Uma das principais preocupações do projeto é evitar traduções que ignorem quem fala, com quem fala e a quem se refere.

O tratamento das variantes considera:

- Gênero fixo dos personagens.
- Escolhas do jogador.
- Referências dinâmicas a Eshmel.
- Concordância nominal e verbal.
- Singular e plural.
- Relações entre personagens.
- Personalidade e tom narrativo.
- Expressões idiomáticas.
- Humor, ironia e sarcasmo.

Seletores binários de gênero são utilizados quando a variação é necessária e suportada pelo formato do jogo.

Não se deve presumir automaticamente que toda ocorrência do pronome inglês "you" corresponde a um destinatário singular ou plural.

## Mecânicas e terminologia

Os textos funcionais recebem atenção especial, pois erros nessas mensagens podem afetar diretamente a jogabilidade.

Entre os elementos considerados estão:

- Habilidades.
- Armas e equipamentos.
- Itens.
- Classes.
- Atributos.
- Batalhões e estratagemas.
- Efeitos de estado.
- Condições de vitória e derrota.
- Objetivos de missão.
- Tutoriais.
- Menus e configurações.

A revisão busca preservar valores numéricos, multiplicadores, probabilidades, condições de ativação, duração e distinções entre dano causado e recebido.

Glossários, travas terminológicas e referências cruzadas são utilizados para reduzir inconsistências.

## Validação técnica

Os arquivos de tradução utilizam o formato MSBT compactado com Zstandard.

As verificações realizadas na base consolidada incluem:

- Integridade dos arquivos MSBT.
- Correspondência dos rótulos LBL1.
- Quantidade e ordem das mensagens.
- Estrutura TXT2.
- Preservação das seções não textuais.
- Controles binários.
- Marcadores especiais.
- Placeholders.
- Seletores de gênero e número.
- Integridade da compactação Zstandard.
- Tamanho descompactado explícito.

As 16.725 entradas classificadas como não linguísticas foram preservadas byte a byte em relação aos arquivos originais.

A reconstrução de arquivos modificados segue o padrão de compactação definido pelo projeto, com Zstandard nível 19 e tamanho descompactado explícito.

A validação estrutural não substitui testes de renderização e funcionamento dentro do jogo.

## Download

Acesse a seção **Releases**:

https://github.com/SEU_USUARIO/Fire-Emblem-Fortunes-Weave-PT-BR/releases

Utilize o pacote de tradução indicado nas instruções da versão.

A tradução é disponibilizada gratuitamente, respeitadas as permissões aplicáveis.

## Como instalar — Eden e ambientes compatíveis

Para versões disponibilizadas no formato de mod RomFS:

1. Baixe o pacote de tradução na seção Releases.
2. Extraia o arquivo ZIP.
3. Abra o emulador.
4. Localize Fire Emblem: Fortune's Weave na biblioteca.
5. Clique com o botão direito sobre o jogo.
6. Selecione Open Mod Data Location, Open Mod Folder ou a opção equivalente.
7. Crie uma pasta chamada FEFW_PTBR.
8. Copie a pasta romfs do pacote para dentro de FEFW_PTBR.
9. Confirme se o mod está habilitado.
10. Configure o idioma original do jogo como inglês, caso necessário.
11. Inicie o jogo.

A estrutura esperada é:

    FEFW_PTBR/
        romfs/
            Msg/
                USen/
                    *.msbt.zst

Não crie uma segunda pasta romfs dentro da primeira.

O patch utiliza os arquivos da localização USen para apresentar os textos em português brasileiro.

Caso outra tradução esteja instalada, desative-a para evitar conflitos.

Os nomes das opções podem variar entre versões do emulador.

## Compatibilidade

A versão de referência utilizada no desenvolvimento foi a base do jogo 1.0.0.

O pacote de tradução não inclui modificações de FPS, arquivos executáveis, firmware ou o jogo completo.

A compatibilidade com outras versões, atualizações, DLCs e diferentes emuladores deve ser confirmada por testes.

Mods de desempenho são independentes da tradução, mas podem apresentar conflitos caso modifiquem os mesmos arquivos.

## Como contribuir

Contribuições da comunidade são bem-vindas.

Ao encontrar um problema, abra uma Issue no GitHub e informe:

- Versão da tradução.
- Versão do jogo.
- Emulador ou ambiente utilizado.
- Capítulo ou localização.
- Personagens envolvidos.
- Texto apresentado.
- Captura de tela, quando possível.
- Descrição do problema.
- Sugestão de correção, se houver.

Evite incluir arquivos completos do jogo ou informações pessoais.

Contribuições devem preservar as diretrizes dos CRIVOS CANÔNICOS, a terminologia estabelecida e a integridade dos arquivos.

## Créditos e direitos autorais

Este é um projeto independente e não oficial, desenvolvido por fãs, com auxílio de ferramentas de inteligência artificial e programação.

O trabalho de revisão e consolidação não substitui os créditos dos responsáveis pela tradução-base. As atribuições e permissões correspondentes devem constar no arquivo CREDITS.md antes da distribuição.

Fire Emblem e os respectivos personagens, textos, marcas e demais conteúdos pertencem aos seus titulares.

Este projeto não possui vínculo oficial com Nintendo ou Intelligent Systems.

É necessária uma cópia legítima e compatível do jogo.

Este repositório não distribui ROMs, firmware, chaves ou cópias completas do jogo.

---

# English

## About the project

Fire Emblem: Fortune's Weave PT-BR is an independent Brazilian Portuguese fan translation and localization project.

Its objective is to preserve the original narrative, character personalities, established terminology and gameplay mechanics while providing natural Brazilian Portuguese dialogue.

The project builds upon an existing translation base and combines multiple layers of linguistic, contextual and technical review.

The workflow uses AI-assisted analysis, Python tools, terminology databases, bilingual comparisons, contextual references and binary validation.

## Project scope

| Metric | Total |
|---|---:|
| Consolidated MSBT.ZST files | 522 |
| Total message entries | 81,102 |
| Textual entries | 64,377 |
| Non-linguistic technical entries | 16,725 |
| Historical review batches, CRIVOS 1.0–4.0 | 39 |
| Cumulative changes across those stages | 1,934 |
| Byte-identical non-linguistic entries | 16,725 |

Cumulative changes may include messages edited during more than one stage. Structural verification is not equivalent to a complete semantic quality guarantee.

## Canonical review methodology

The project uses a cumulative quality-control methodology named CRIVO CANÔNICO, or Canonical Review.

### Canonical Reviews 1.0 and 2.0 — Linguistic and contextual foundations

The initial stages established translation and proofreading guidelines, covering semantic fidelity, grammar, character references, contextual dialogue, terminology, gender agreement and binary control preservation.

Their historical consolidation recorded 737 changes.

### Canonical Review 3.0 — Contextual and terminological refinement

The third stage expanded the review of suspected translation issues.

It considered speaker and addressee identification, character relationships, narrative context, gender ambiguity, canonical terminology and consistency across files.

Fifteen review batches resulted in 568 consolidated changes relative to the preceding version.

### Canonical Review 4.0 — Residual review and consolidation

The BAT28 workflow reported screening coverage of all 64,377 textual entries and flagged 1,895 messages for further investigation.

Ten review batches addressed semantic accuracy, dialogue context, terminology, gameplay mechanics, gender variants and technical integrity.

The consolidated version incorporated 629 changes across 249 files.

Automated screening coverage must not be interpreted as conclusive independent semantic approval of every message.

### Canonical Review 5.0 — Independent pre-release audit

The initial audit verified the structure of all 81,102 entries across 522 files and confirmed that all 16,725 non-linguistic entries remained byte-identical to the originals.

The directed semantic review examined 199 messages, identified six issues and recorded five inconclusive cases.

No critical issue was confirmed within that sample.

### Canonical Review 5.2 — Continuous review and correction

This stage introduces a resumable batch-processing workflow intended to evaluate textual entries individually, apply confirmed corrections, validate modified files and maintain traceable checkpoints.

Full semantic coverage of this stage has not yet been certified.

## Character dialogue and localization

The project considers speaker identity, addressee identity, character relationships, narrative context, tone, personality, idiomatic expressions, grammatical gender and number agreement.

Dynamic gender variants are preserved or implemented when required by player choices and supported by the message format.

Fixed-gender characters must not be assigned unnecessary dynamic variants.

## Gameplay terminology

Particular attention is given to skill descriptions, weapons, items, classes, combat attributes, status effects, activation conditions, victory conditions, mission objectives, tutorials and interface text.

The translation aims to preserve numerical values, probabilities, multipliers, targets, conditions and gameplay consequences.

Cross-file consistency checks help maintain agreement between menus, tutorials, item descriptions, skill descriptions and narrative references.

## Technical validation

The translation uses Zstandard-compressed MSBT message files.

Validation includes message labels, TXT2 structure, message counts and ordering, non-text sections, placeholders, binary controls, gender selectors, number selectors and compression integrity.

The 16,725 non-linguistic entries have been verified against the original English files and remain byte-identical.

In-game rendering and compatibility testing remain necessary.

## Download

Visit the Releases section:

https://github.com/SEU_USUARIO/Fire-Emblem-Fortunes-Weave-PT-BR/releases

Download the appropriate Brazilian Portuguese translation package and follow its release-specific instructions.

## Installation — Eden and compatible environments

For releases provided as a RomFS mod:

1. Download the translation package.
2. Extract the ZIP archive.
3. Launch your emulator.
4. Locate Fire Emblem: Fortune's Weave.
5. Right-click the game.
6. Open its mod data directory.
7. Create a folder named FEFW_PTBR.
8. Copy the extracted romfs folder into it.
9. Enable the translation mod.
10. Set the original game language to English if required.
11. Launch the game.

Expected directory structure:

    FEFW_PTBR/
        romfs/
            Msg/
                USen/
                    *.msbt.zst

The patch replaces text resources associated with the USen localization.

Disable conflicting translation mods before launching the game.

## Compatibility

The reference game version used during development was 1.0.0.

Compatibility with other updates, DLCs, emulator versions and environments requires testing.

Performance and FPS mods are separate from this localization project.

## Contributing

Community feedback, proofreading and technical contributions are welcome.

When reporting a problem, please provide the translation version, game version, emulator, chapter, character context, displayed text, screenshot if available and a description of the issue.

Open an Issue or submit a contribution through GitHub.

All changes should preserve the project's canonical terminology, localization guidelines and binary integrity.

## Credits and disclaimer

This is an unofficial, AI-assisted fan localization and technical review project.

Original translation contributors must receive appropriate credit, and distribution permissions must be verified before releasing derivative translation files.

Fire Emblem and all related intellectual property belong to their respective owners.

This project is not affiliated with Nintendo or Intelligent Systems.

A legitimate, compatible copy of the game is required.

No complete game ROMs, firmware or console keys are distributed by this repository.

---

**Fire Emblem: Fortune's Weave PT-BR — Brazilian Portuguese translation, tradução português brasileiro, fan translation, localization patch and community proofreading project.**
