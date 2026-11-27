# Fire Emblem: Fortune's Weave — Tradução PT-BR

**Brazilian Portuguese Fan Translation · Tradução para Português Brasileiro · FEFW PT-BR**

Projeto independente de tradução, localização e revisão de Fire Emblem: Fortune's Weave, com foco na fidelidade ao original, no contexto narrativo, na naturalidade do português brasileiro e na precisão das mecânicas de jogo.

Independent Brazilian Portuguese fan localization, combining contextual proofreading, terminology review and technical validation.

[![Baixar tradução PT-BR / Download](https://img.shields.io/badge/DOWNLOAD-PT--BR-238636?style=for-the-badge)](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/download/v1.0.0-rc.1/Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip)
[![Release](https://img.shields.io/badge/Versão-v1.0.0--RC1-0969DA?style=for-the-badge)](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/tag/v1.0.0-rc.1)
![Idioma](https://img.shields.io/badge/Idioma-PT--BR-009739)
![Base](https://img.shields.io/badge/Base-CRIVO%204.0-blue)
![Projeto](https://img.shields.io/badge/Project-Community-orange)

**[Baixar tradução / Download translation (ZIP, 6,28 MB)](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/download/v1.0.0-rc.1/Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip)**

[Português](#português) · [English](#english) · [English standalone README](docs/README.en.md) · [Todas as versões / All releases](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases)

[Instalação PT-BR](docs/instalacao/pt-br.md) · [Installation EN](docs/instalacao/en.md) · [Metodologia / Methodology](docs/revisao/metodologia.md) · [Ferramentas / Tools](tools/README.md) · [Reutilização / Reuse](docs/reutilizacao.md)

---

## Português

### Sobre o projeto

A proposta é disponibilizar gratuitamente uma tradução de Fire Emblem: Fortune's Weave em português brasileiro, construída a partir de uma tradução-base e de sucessivas etapas de revisão assistida por IA, análise contextual e validação técnica.

O trabalho busca preservar o significado do inglês original, a personalidade dos personagens, o tom das cenas e a precisão das informações que influenciam as decisões do jogador. Além do patch, o repositório disponibiliza materiais e ferramentas para que qualquer interessado possa continuar a revisão de forma independente.

**Versão pública:** v1.0.0 RC1, baseada na consolidação do CRIVO CANÔNICO 4.0. Trata-se de uma versão candidata, não de uma certificação de perfeição linguística ou de compatibilidade integral no jogo.

### Download e instalação

Baixe o arquivo **[Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/download/v1.0.0-rc.1/Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip)**, disponível na seção **Assets** da [Release](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/tag/v1.0.0-rc.1). Não baixe o arquivo automático `Source code (zip)` para instalar a tradução.

A tradução substitui os textos do inglês dos Estados Unidos (USen) por português brasileiro. A versão de referência do jogo é **1.0.0**. Não é necessário instalar Python, executar BATs, utilizar inteligência artificial ou modificar o executável para jogar.

#### Método 1 — Pasta de mods do emulador (recomendado)

1. Baixe o ZIP da tradução e extraia seu conteúdo em uma pasta chamada `FEFW_PTBR`.
2. No Eden ou em outro emulador compatível, clique com o botão direito sobre o jogo e abra sua pasta de mods. A opção pode se chamar **Open Mod Data Location** ou **Open Mod Folder**.
3. Copie a pasta `FEFW_PTBR` para dentro da pasta de mods. Se estiver atualizando a mesma instalação, aceite substituir os arquivos existentes. Desative outras traduções que alterem os mesmos recursos.
4. Confirme que o mod está ativado, selecione **English (US)** no jogo ou nas configurações do sistema emulado e inicie o jogo.

A estrutura deve ficar assim:

```text
Pasta de mods do jogo/
└── FEFW_PTBR/
    └── romfs/
        └── Msg/
            └── USen/
                └── *.msbt.zst
```

Não deixe uma pasta `romfs` dentro de outra `romfs`, nem uma segunda pasta `FEFW_PTBR` dentro da primeira. Os arquivos TXT do ZIP são apenas instruções. Este ZIP é um mod de recursos, não uma atualização NSP.

#### Método 2 — Substituição direta em uma RomFS extraída

1. Feche o jogo e faça backup da pasta `Msg/USen/` da RomFS de destino.
2. Abra o ZIP extraído, entre em `romfs/Msg/USen/` e copie os 522 arquivos `.msbt.zst` para a pasta `Msg/USen/` da sua RomFS extraída.
3. Quando solicitado, escolha **Substituir os arquivos no destino**. Não apague os demais arquivos do jogo.
4. Abra o jogo no ambiente que utiliza a RomFS modificada e selecione **English (US)**.

Não tente inserir a pasta diretamente dentro de um arquivo NSP ou XCI fechado.

#### Como preservar o inglês e substituir outro idioma

A pasta `USen` determina a localização substituída. Se quiser preservar os textos em inglês, identifique o nome exato da pasta do idioma desejado dentro de `Msg/` na sua RomFS. Renomeie somente a pasta `USen` da **cópia do patch** para esse nome, respeitando maiúsculas e minúsculas. Instale normalmente e selecione o idioma correspondente no jogo.

Isso substitui uma localização existente; não adiciona um novo idioma ao menu. A compatibilidade depende da versão e dos recursos daquela localização. Mantenha backup e teste antes de continuar.

#### Solução de problemas, atualização e desinstalação

| Situação | O que conferir |
| --- | --- |
| O jogo continua em inglês | Caminho da pasta `romfs`, ativação do mod, idioma English (US) e conflitos com outras traduções. |
| A tradução não aparece na lista de mods | Confirme o diretório de mods correto do jogo e elimine pastas duplicadas na estrutura. |
| Textos estranhos, ausentes ou falhas | Teste a versão de referência, desative mods concorrentes e restaure o backup se necessário. |
| Atualizar a tradução | Feche o jogo, substitua os arquivos da instalação anterior e reinicie. |
| Remover a tradução | Desative/remova o mod ou restaure os arquivos originais da RomFS. |

A tradução não inclui patch de FPS, ROM, firmware, chaves ou executável do jogo. Mods de desempenho são independentes e podem coexistir se não substituírem os mesmos recursos. Outras versões do jogo, idiomas e ambientes ainda não possuem certificação integral de compatibilidade.

[Guia completo de instalação](docs/instalacao/pt-br.md) · [Limitações conhecidas](docs/versoes/v1.0.0-rc.1/limitacoes.md)

### Dimensão do trabalho

| Indicador | Total |
| --- | ---: |
| Arquivos MSBT.ZST na tradução consolidada | 522 |
| Entradas de mensagens inventariadas | 81.102 |
| Entradas textuais | 64.377 |
| Entradas sem conteúdo linguístico preservadas | 16.725 |
| Lotes históricos dos CRIVOS 1 a 4 | 39 |
| Alterações acumuladas nos CRIVOS 1 a 4 | 1.934 |
| Alterações do CRIVO 4.0 | 629 |
| Arquivos modificados no CRIVO 4.0 | 249 |

As 1.934 alterações correspondem aos deltas das consolidações (737 + 568 + 629). Uma mesma mensagem pode ter sido corrigida em mais de uma etapa. Os totais não representam 1.934 IDs necessariamente distintos nem certificação semântica de todas as mensagens.

As 16.725 entradas sem conteúdo linguístico incluem mensagens vazias, marcadores, símbolos e controles internos. Foram preservadas byte a byte em relação ao original. Descrições de habilidades, armas, itens e tutoriais são entradas textuais e fazem parte do trabalho de localização.

### CRIVOS CANÔNICOS — Metodologia de revisão

A metodologia é cumulativa: cada CRIVO acrescenta verificações e utiliza as decisões anteriores como referência, sem desfazer correções válidas sem evidência. A IA auxilia na interpretação linguística; Python executa operações determinísticas de extração, comparação, reconstrução, compactação, auditoria e controle de progresso.

| Etapa | Processo documentado | Resultado ou estado |
| --- | --- | --- |
| **CRIVO 1.0** | Comparação EN/PT, fidelidade semântica, falante, destinatário, referente, tom e preservação dos controles. | Fundação da metodologia. |
| **CRIVO 2.0** | Decisões individuais, justificativas contextuais, glossário obrigatório, fontes restritas e preservação das escolhas válidas. | CRIVOS 1–2: 737 alterações em 14 lotes. |
| **CRIVO 3.0** | Aprofundamento de contexto, gênero, número, concordância e terminologia canônica. | 2.865 IDs sinalizados; 568 alterações em 15 lotes. |
| **CRIVO 4.0** | Triagem integral assistida do corpus textual (BAT28), revisão residual e merge validado. | 64.377 entradas triadas; 1.895 sinalizadas; 629 mudanças em 249 arquivos, 10 lotes. |
| **CRIVO 5.0** | Auditoria estrutural independente e revisão semântica dirigida. | 81.102 entradas verificadas estruturalmente; 199 textos avaliados semanticamente. |
| **CRIVO 5.1 / 5.2** | Diretrizes para revisão semântica contínua, correção imediata em cópia de trabalho, validação e checkpoints. | Trabalho posterior parcial; não incorporado à RC1. |

Os prompts originais dos CRIVOS 1 e 2 estão preservados no repositório. Os estágios posteriores são descritos com base nos registros históricos e nas auditorias disponíveis. No CRIVO 4, os seis primeiros lotes possuem decisões detalhadas; os quatro últimos possuem comprovação binária de integração, mas não relatórios individuais completos. Triagem integral não equivale a avaliação semântica individual certificada.

#### Fidelidade, contexto e personalidade

O processo de revisão considera a frase original, a tradução atual, as variantes e as falas anteriores e posteriores em inglês e português. Quando necessário, deve-se ampliar para a cena inteira e identificar falante, destinatário, referente, relações familiares, hierarquia, rota narrativa, intenção, emoção e tom.

São investigados erros de sentido, omissões, adições, negações, causalidade, temporalidade, expressões idiomáticas, humor, ironia e concordância. A revisão deve preservar traduções corretas e naturais, evitando alterações arbitrárias por preferência estilística. A proximidade de índices no MSBT não comprova que as mensagens pertençam à mesma cena.

#### Gênero, número e variantes dinâmicas

A flexão deve considerar quem fala, com quem fala e a quem a mensagem se refere. O pronome inglês `you` não é automaticamente singular nem plural. A escolha depende do contexto da cena.

Personagens de gênero fixo devem receber a concordância apropriada; seletores binários devem ser empregados apenas quando a flexão realmente depender da escolha de Eshmel e quando o formato estiver tecnicamente comprovado. Todas as variantes relevantes devem ser avaliadas, preservando seus argumentos dinâmicos.

#### Mecânicas, terminologia e interface

A tradução de habilidades, armas, itens, classes, batalhões, estratagemas, efeitos de estado, objetivos, condições de vitória e derrota, tutoriais e menus exige atenção especial.

A revisão deve comparar agente, alvo, condição de ativação, efeito, valor, probabilidade, duração, momento e exceções. Deve distinguir dano causado de dano recebido, ação opcional de automática, redução em determinada porcentagem de redução para determinada porcentagem e efeitos garantidos de efeitos probabilísticos.

O glossário e as travas terminológicas ajudam a manter coerência entre nomes e descrições, comandos e tutoriais, localidades e diálogos, objetivos e regras de missão. Quando houver dúvida, consulte as referências disponíveis; não invente fórmulas, contexto ou informações canônicas.

[Metodologia completa](docs/revisao/metodologia.md) · [Prompts e materiais de revisão](revisao/README.md) · [Glossário](revisao/terminologia/glossario.txt) · [Travas BAT22](revisao/terminologia/travas-bat22.csv) · [Política de fontes](revisao/fontes/politica-canonica.md)

### Validação técnica e estado da versão

A documentação da RC1 registra a comparação dos 522 arquivos com os originais locais em inglês, incluindo descompactação Zstandard, rótulos LBL1, contagem e ordem das mensagens, estrutura TXT2, seções não textuais e preservação das entradas não linguísticas. O ZIP passou na verificação CRC e os 522 arquivos de tradução correspondem byte a byte à consolidação escolhida.

Os frames Zstandard registram explicitamente o tamanho descompactado e não utilizam checksum adicional. O nível 19 é o parâmetro histórico de reconstrução. Em futuras correções, devem ser preservados os controles binários, placeholders, glifos, variantes, terminadores e mensagens não autorizadas, com validação de offsets e round-trip.

**CRIVO 5.0:** a avaliação semântica dirigida de 199 mensagens registrou 188 corretas, quatro achados altos, dois médios, cinco casos inconclusivos e nenhum achado crítico nessa seleção. Cinco casos de ordenação de controles ficaram pendentes de testes no jogo. As correções posteriores dos CRIVOS 5/5.2 **não estão incluídas na RC1**. Esses achados e os procedimentos de continuidade estão documentados para quem desejar investigá-los.

Validação estrutural e cobertura semântica são medidas diferentes. Nenhuma delas, isoladamente, substitui testes completos de renderização, comportamento dos controles e jogabilidade.

[Validação técnica](docs/revisao/validacao-tecnica.md) · [Limitações da RC1](docs/versoes/v1.0.0-rc.1/limitacoes.md) · [Notas da versão](docs/versoes/v1.0.0-rc.1/notas.md)

### Projeto aberto à comunidade — sem compromisso de manutenção

Este projeto é disponibilizado como ponto de partida para quem deseja jogar, revisar, estudar ou desenvolver uma versão melhor. Você pode utilizar as contribuições próprias do projeto, modificar os materiais, criar forks, adaptar ferramentas, glossários e prompts ou continuar o trabalho utilizando sua própria IA, dentro dos direitos que podemos conceder.

**Não é necessário pedir autorização prévia nem dar crédito pelas contribuições próprias deste projeto.** Você não precisa abrir uma issue ou aguardar aprovação para fazer uma correção independente. Também pode desenvolver e publicar sua própria adaptação, respeitando as permissões e os direitos de terceiros.

Não há compromisso de manutenção contínua, suporte individual, resposta a issues, aceitação de pull requests, correção de pequenos detalhes ou lançamento de novas versões. O material é disponibilizado como está, sem garantias de funcionamento, precisão ou suporte.

[Política completa de reutilização](docs/reutilizacao.md) · [Como contribuir](CONTRIBUTING.md) · [Créditos](CREDITS.md)

### Como continuar a revisão com sua própria IA

Para colaboradores, as ferramentas e os materiais editoriais estão separados da tradução destinada aos jogadores.

1. Baixe o ZIP da tradução e obtenha localmente os arquivos originais em inglês a partir da sua própria cópia legítima do jogo. Trabalhe sempre com backup.
2. Consulte os prompts dos CRIVOS, a metodologia, o glossário, as travas e a política de referências.
3. Utilize o validador offline para comparar a estrutura dos arquivos e, opcionalmente, exportar os pares EN/PT em JSONL para análise local.
4. Utilize a IA de sua preferência ou faça a revisão manual, organizando lotes por arquivo e cena. Registre uma decisão individual — MANTER, CORRIGIR ou INCONCLUSIVO — por ID, com evidência específica.
5. Aplique apenas correções comprovadas à cópia de trabalho, valide os arquivos reconstruídos, preserve o histórico e teste o resultado no jogo.

Para usar o validador com Python 3.10 ou superior, execute a partir da raiz do repositório:

```sh
python -m pip install -r tools/requirements.txt
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen --jsonl local_pairs.jsonl
```

Substitua os caminhos de exemplo pelos caminhos dos seus arquivos. O JSONL contém textos e bytes do jogo: mantenha-o local. Os scripts históricos exigem adaptação à estrutura local e alguns podem consumir franquia do Codex. Não são uma implementação integral certificada do CRIVO 5.2. Consulte o [guia de ferramentas](tools/README.md) antes de executá-los.

---

## English

### About the project

Fire Emblem: Fortune's Weave PT-BR is an independent Brazilian Portuguese fan translation and localization project. It builds upon an existing translation base through successive layers of AI-assisted linguistic and contextual review, terminology checks and technical validation.

The goal is to preserve narrative meaning, character personalities, dialogue tone and accurate gameplay information while producing natural Brazilian Portuguese. The repository also shares tools and editorial materials so the community can continue the work independently.

**Public version:** v1.0.0 RC1, based on consolidated Canonical Review (CRIVO CANÔNICO) 4.0. This is a release candidate, not a guarantee of flawless localization or complete in-game compatibility.

### Download and installation

Download **[Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/download/v1.0.0-rc.1/Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip)** from the **Assets** section of the [release](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/tag/v1.0.0-rc.1). The automatically generated `Source code (zip)` is not the playable translation package.

The patch replaces US English (USen) text resources with Brazilian Portuguese. The reference game version is **1.0.0**. Python, BAT scripts, AI tools and executable modifications are not required to play.

#### Method 1 — Emulator mod folder (recommended)

1. Download and extract the translation ZIP into a folder named `FEFW_PTBR`.
2. In Eden or another compatible emulator, right-click the game and open its mod directory (**Open Mod Data Location**, **Open Mod Folder**, or equivalent).
3. Copy `FEFW_PTBR` into the game's mod directory. If updating the same installation, accept file replacement. Disable conflicting translation mods.
4. Enable the mod, select **English (US)** as the game or emulated system language, and launch the game.

Expected layout:

```text
Game mod folder/
└── FEFW_PTBR/
    └── romfs/
        └── Msg/
            └── USen/
                └── *.msbt.zst
```

Avoid duplicate `romfs/romfs` or `FEFW_PTBR/FEFW_PTBR` folders. The TXT files are installation instructions; this ZIP is a resource mod, not an NSP update.

#### Method 2 — Replace files in an extracted RomFS

1. Close the game and back up the target RomFS `Msg/USen/` folder.
2. Open the extracted patch's `romfs/Msg/USen/` directory and copy all 522 `.msbt.zst` files into the matching `Msg/USen/` directory of your extracted RomFS.
3. Accept replacement of matching files without deleting unrelated game resources.
4. Launch the game in the environment using the modified RomFS and select **English (US)**.

Do not attempt to copy the folder directly into a closed NSP or XCI archive.

#### Preserve English and replace a different language

Locate the exact target locale directory name under `Msg/` in your own RomFS. Rename only `USen` in the **patch copy** to that name, respecting case. Install the patch and select the corresponding language.

This replaces an existing locale, rather than adding a new language option. Compatibility depends on matching resources and game versions; keep a backup and test first.

#### Troubleshooting, updating and uninstalling

| Issue | What to check |
| --- | --- |
| English text still appears | Mod directory structure, mod activation, English (US) language setting and conflicting translations. |
| Mod is not listed | Correct game mod directory and absence of duplicate nested folders. |
| Missing or abnormal text, or crashes | Reference game version, conflicting mods; restore backups when necessary. |
| Update the translation | Close the game, replace files from the previous installation and restart. |
| Uninstall | Disable/remove the mod or restore the original RomFS backup. |

The patch does not include an FPS mod, ROM, firmware, console keys or game executable. Performance mods may coexist if they do not overwrite the same resources. Other game versions, locales and environments have not been comprehensively certified.

[Full installation guide](docs/instalacao/en.md) · [Known limitations](docs/versoes/v1.0.0-rc.1/limitacoes.md)

### Project scope

| Metric | Total |
| --- | ---: |
| Consolidated MSBT.ZST translation files | 522 |
| Inventoried message entries | 81,102 |
| Textual entries | 64,377 |
| Preserved non-linguistic entries | 16,725 |
| Historical review batches, CRIVOS 1–4 | 39 |
| Cumulative changes across CRIVOS 1–4 | 1,934 |
| Canonical Review 4.0 changes | 629 |
| Files changed in Canonical Review 4.0 | 249 |

The 1,934 changes are cumulative deltas (737 + 568 + 629), not necessarily unique IDs. Inventory and structural coverage do not establish comprehensive semantic approval.

Non-linguistic entries include empty messages, markers, symbols and internal controls. All 16,725 were preserved byte for byte against the original. Gameplay descriptions, items, skills and tutorials belong to the textual corpus.

### Canonical Review methodology (CRIVOS CANÔNICOS)

Each stage adds quality checks while retaining previous valid decisions. AI assists language interpretation; Python performs deterministic extraction, comparison, reconstruction, compression, auditing and progress tracking.

| Stage | Documented procedure | Result or status |
| --- | --- | --- |
| **Canonical Review 1.0** | EN/PT comparison, fidelity, speaker, addressee, referent, tone and control preservation. | Methodological foundation. |
| **Canonical Review 2.0** | Individual decisions, contextual evidence, mandatory glossary and restricted references. | Reviews 1–2: 737 changes across 14 batches. |
| **Canonical Review 3.0** | Deeper context, gender, number, agreement and canonical terminology. | 2,865 flagged IDs; 568 changes across 15 batches. |
| **Canonical Review 4.0** | Assisted screening of the full textual corpus (BAT28), residual review and validated merge. | 64,377 screened; 1,895 flagged; 629 changes across 249 files, 10 batches. |
| **Canonical Review 5.0** | Independent structural audit and targeted semantic assessment. | 81,102 structurally checked entries; 199 semantically assessed messages. |
| **Canonical Reviews 5.1 / 5.2** | Continuous semantic review guidelines, immediate corrections in a working copy, validation and checkpoints. | Partial follow-up work, not included in RC1. |

The original Portuguese prompts for Reviews 1–2 are preserved. Later stages are described using historical records and audits. The first six Review 4 batches have detailed decisions; the last four have binary integration evidence but no complete per-entry reports. Full screening is not equivalent to certified individual semantic review.

#### Narrative context and character voice

Compare the English original, current Portuguese wording, all relevant variants and surrounding dialogue in both languages. Expand to the complete scene when necessary, identifying speakers, addressees, referents, hierarchy, relationships, narrative route, intentions, emotions and tone.

Check meaning, omissions, additions, negation, cause, timing, idioms, humor, irony and agreement. Preserve valid translations rather than rewriting them for stylistic preference. Neighboring message indices alone do not prove scene continuity.

#### Gender, number and dynamic variants

Resolve gender and number using evidence about the speaker, addressee and referenced character. English `you` must not be assumed to be singular or plural. Fixed-gender characters should use the appropriate agreement. Dynamic gender selectors should be used only for genuinely player-choice-dependent references to Eshmel, where technically supported. Review all relevant branches and preserve dynamic arguments.

#### Gameplay, terminology and interface

Skills, weapons, items, classes, battalions, gambits, status effects, objectives, victory and defeat conditions, tutorials and menus require careful review of the actor, target, activation, effect, value, probability, duration, timing and exceptions.

Distinguish dealt from received damage, optional from automatic actions, reduction by a percentage from reduction to a percentage, and guaranteed from probabilistic effects. Cross-check item and skill names against descriptions, menu labels against tutorials, map names against dialogue, and mission objectives against rules. Use the glossary, terminology locks and documented reference policy. Never invent mechanics or contextual evidence.

[Full methodology](docs/revisao/metodologia.md#english) · [Review materials](revisao/README.md) · [Glossary](revisao/terminologia/glossario.txt) · [BAT22 terminology locks](revisao/terminologia/travas-bat22.csv) · [Source policy](revisao/fontes/politica-canonica.md)

### Technical validation and release status

RC1 documentation records the comparison of all 522 files against local English originals, including Zstandard decompression, LBL1 labels, TXT2 message counts and order, non-text sections and preservation of non-linguistic entries. The ZIP passed CRC checks, and all 522 translation files match the selected consolidated base byte for byte.

Zstandard frames explicitly record the decompressed size and have no additional checksum. Level 19 is the historical reconstruction setting. Future edits should preserve binary controls, placeholders, glyphs, selectors, terminators and unaffected messages, while validating offsets and round-trip results.

**Canonical Review 5.0:** its directed semantic assessment of 199 messages recorded 188 correct, four high-severity findings, two medium findings, five inconclusive cases and no confirmed critical issues within that selection. Five control-order cases require in-game testing. Subsequent Review 5/5.2 corrections **are not included in RC1**. Findings and suggested workflows are documented for independent contributors.

Structural verification and semantic coverage are different metrics. Neither replaces complete in-game rendering, dynamic-control and gameplay tests.

[Technical validation](docs/revisao/validacao-tecnica.md#english) · [RC1 limitations](docs/versoes/v1.0.0-rc.1/limitacoes.md) · [Release notes](docs/versoes/v1.0.0-rc.1/notas.md)

### Open community project — no ongoing maintenance commitment

This project is shared as a starting point for players, proofreaders and independent contributors. Feel free to use, modify, fork and improve the project's own contributions, adapt tools, glossaries and prompts, or continue the work using your preferred AI, within the rights we can grant.

**No prior permission or attribution is required for this project's own contributions.** You do not need to open an issue or wait for approval before making an independent correction. You may develop and publish your own adaptations, subject to applicable third-party rights and permissions.

There is no commitment to ongoing maintenance, individual support, issue responses, pull request acceptance, minor fixes or future releases. The material is provided as is, without guarantees of operation, accuracy or support.

[Reuse policy](docs/reutilizacao.md#english) · [Contributing](CONTRIBUTING.md) · [Credits](CREDITS.md#english)

### Continue the review with your own AI

1. Obtain the translation ZIP and local English resources from your own legitimate copy of the game. Keep backups.
2. Consult the canonical methodology, original prompts, glossary, terminology locks and source policy.
3. Use the offline validator to compare file structure and optionally export EN/PT message pairs into a local JSONL file.
4. Use your preferred AI or review manually, organizing batches by file and scene. Record individual KEEP, CORRECT or INCONCLUSIVE decisions with specific evidence.
5. Apply supported corrections to a working copy, validate rebuilt files, retain the history and test results in-game.

With Python 3.10 or newer, run from the repository root:

```sh
python -m pip install -r tools/requirements.txt
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen --jsonl local_pairs.jsonl
```

Replace example paths with your local paths. Keep the JSONL private and local because it contains game text and raw bytes. Historical scripts require adaptation to local data; some invoke Codex and consume usage. They are not a certified complete Review 5.2 engine. Read the [tools guide](tools/README.md) before running them.

---

## Documentação e arquivos / Documentation and files

| Material / Resource | Acesso / Link |
| --- | --- |
| Downloads / Releases | [Releases](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases) |
| English standalone README | [docs/README.en.md](docs/README.en.md) |
| Instalação / Installation | [PT-BR](docs/instalacao/pt-br.md) · [EN](docs/instalacao/en.md) |
| Metodologia dos CRIVOS / Canonical methodology | [Metodologia](docs/revisao/metodologia.md) |
| Validação técnica / Technical validation | [Validação](docs/revisao/validacao-tecnica.md) |
| Histórico / Changelog | [CHANGELOG.md](CHANGELOG.md) |
| Estado da versão / Release status | [Limitações](docs/versoes/v1.0.0-rc.1/limitacoes.md) · [Notas](docs/versoes/v1.0.0-rc.1/notas.md) |
| Integridade / Integrity | [SHA-256 do ZIP](docs/versoes/v1.0.0-rc.1/sha256sums.txt) · [Manifesto por arquivo](docs/versoes/v1.0.0-rc.1/manifesto-sha256.json) |
| Materiais de revisão / Review materials | [revisao/README.md](revisao/README.md) |
| Prompts originais / Original prompts | [CRIVO 1](revisao/prompts/crivo-1.txt) · [CRIVO 2](revisao/prompts/crivo-2.txt) |
| Terminologia / Terminology | [Glossário](revisao/terminologia/glossario.txt) · [Travas](revisao/terminologia/travas-bat22.csv) |
| Referências / References | [Política canônica](revisao/fontes/politica-canonica.md) · [Domínios autorizados](revisao/fontes/dominios-autorizados.txt) |
| Ferramentas / Tools | [tools/README.md](tools/README.md) · [Histórico](tools/historico/) |
| Contribuições / Contributions | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Reutilização / Reuse | [docs/reutilizacao.md](docs/reutilizacao.md) |
| Créditos / Credits | [CREDITS.md](CREDITS.md) |

## Integridade do download / Download integrity

**Arquivo / File:** `Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip`

**SHA-256:**

```text
3183fce2866fff34686485d9346d21026b5ddfa9bbc7f7e7d73a65a86a2480e4
```

No Windows / On Windows (PowerShell):

```powershell
Get-FileHash .\Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip -Algorithm SHA256
```

O hash deve corresponder ao valor publicado. / The result should match the published hash.

## Créditos e direitos / Credits and rights

Projeto de fãs, independente e assistido por IA. Fire Emblem, Nintendo, Intelligent Systems e os conteúdos de terceiros pertencem aos respectivos titulares. A autoria e as permissões da tradução-base ainda precisam ser confirmadas, conforme [CREDITS.md](CREDITS.md). A liberdade de reutilização das contribuições próprias não concede direitos sobre a tradução-base, os textos do jogo ou outros materiais de terceiros. Respeite as atribuições e permissões aplicáveis. É necessária uma cópia legítima e compatível do jogo.

Independent, AI-assisted fan project. Fire Emblem, Nintendo, Intelligent Systems and third-party content belong to their respective rights holders. Base translation authorship and distribution permissions still require confirmation, as documented in [CREDITS.md](CREDITS.md). Permission to reuse this project's own work does not grant rights over the base translation, game text or third-party materials. Respect applicable attribution and permissions. A legitimate, compatible copy of the game is required.

**Projeto não oficial, sem vínculo com Nintendo ou Intelligent Systems. / Unofficial project, not affiliated with Nintendo or Intelligent Systems.**

---

[Baixar a tradução PT-BR / Download Brazilian Portuguese translation](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/download/v1.0.0-rc.1/Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip) · [Todas as versões / All releases](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases)
