# Fire Emblem: Fortune's Weave — Tradução PT-BR

**Brazilian Portuguese fan translation | Tradução português brasileiro | FEFW PT-BR | Localization patch**

Tradução e revisão comunitária independente para Fire Emblem: Fortune's Weave, com foco na fidelidade narrativa, na naturalidade do português brasileiro, na terminologia e nas mecânicas do jogo.

[![PT-BR](https://img.shields.io/badge/Idioma-PT--BR-green)](#português) ![CRIVO](https://img.shields.io/badge/Base-CRIVO%204.0-blue) ![Status](https://img.shields.io/badge/Status-Community%20RC-orange)

[Português](#português) · [English](#english) · [Metodologia / Methodology](docs/METODOLOGIA_CRIVOS.md) · [Ferramentas / Tools](tools/README.md) · [Reutilização / Reuse](REUSE.md)

## Português

### Download e instalação

Abra a aba **Releases** deste repositório e baixe o ZIP `Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip` quando publicado. A tradução substitui o inglês por português.

- **Pasta de mods:** extraia em `FEFW_PTBR`, coloque a pasta na área de mods do jogo no emulador e habilite. Se estiver atualizando, aceite substituir os arquivos. Selecione inglês no jogo.
- **RomFS extraída:** faça backup e copie os arquivos da tradução para `romfs/Msg/USen`, aceitando substituir os correspondentes.
- **Outro idioma:** renomeie `USen` para o nome exato da pasta do idioma de destino, se os recursos forem compatíveis, e selecione esse idioma no jogo.

Veja o [guia de instalação completo](docs/INSTALACAO_PTBR.md), com estrutura de pastas, troca de idioma e solução de problemas. A versão de referência é 1.0.0. Não inclui patch de FPS, ROM ou firmware.

### Revisão e qualidade

| Indicador | Total |
|---|---:|
| Arquivos MSBT.ZST | 522 |
| Entradas de mensagens | 81.102 |
| Entradas textuais | 64.377 |
| Entradas não linguísticas preservadas | 16.725 |
| Alterações acumuladas nos CRIVOS 1–4 | 1.934 |

Os CRIVOS CANÔNICOS combinam comparação EN/PT, contexto de cena, personalidade e gênero dos personagens, glossários, terminologia, mecânicas, controles especiais e validação binária. O CRIVO 4.0 incorporou 629 mudanças em 249 arquivos; o CRIVO 5.0 auditou toda a estrutura e analisou semanticamente uma amostra dirigida de 199 mensagens. As correções propostas no CRIVO 5 e o progresso posterior do 5.2 **não estão incluídos** neste ZIP escolhido para publicação. Não se afirma revisão semântica integral certificada nem funcionamento em todo o jogo. Consulte [metodologia detalhada](docs/METODOLOGIA_CRIVOS.md) e [limites conhecidos](docs/ESTADO_DA_VERSAO.md).

### Projeto aberto à comunidade

Use, modifique, faça fork, melhore, reaproveite os scripts e prompts com a IA de sua preferência. Não é necessário dar crédito pelas nossas próprias contribuições. Não há compromisso de manutenção ativa, de resposta a issues ou de correção individual de pequenos problemas. Faça suas próprias revisões e publique suas adaptações quando tiver as permissões necessárias. Veja [reutilização](REUSE.md) e [créditos](CREDITS.md).

## English

Independent Brazilian Portuguese localization and fan translation for Fire Emblem: Fortune's Weave, focused on narrative fidelity, natural dialogue, terminology and gameplay mechanics.

### Download and installation

Open this repository's **Releases** tab and download `Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip` when published. It replaces English text with Brazilian Portuguese.

- **Emulator mod folder:** extract into `FEFW_PTBR`, copy the folder into the game's mod directory and enable it. Accept file replacement when updating. Select English.
- **Extracted RomFS:** back up the target and copy the translation files into `romfs/Msg/USen`, replacing matching files.
- **Another language:** rename `USen` to the exact target locale directory name if resources are compatible, then select that language.

See the [complete installation guide](docs/INSTALLATION_EN.md). Reference game base: 1.0.0. No FPS mod, game ROM or firmware included.

### Review and validation

The consolidated patch contains 522 MSBT.ZST files, 81,102 message entries, 64,377 textual entries and 16,725 preserved non-linguistic entries. Canonical Reviews 1–4 recorded 1,934 cumulative changes (not unique message IDs). Canonical Review 4 added 629 changes across 249 files. Canonical Review 5 checked the full structure but semantically evaluated only 199 targeted messages. Its proposed fixes and later 5.2 work are **not included** in this selected CRIVO 4 release. Full semantic coverage and complete in-game testing are not certified. See the [methodology](docs/METODOLOGIA_CRIVOS.md) and [known limitations](docs/ESTADO_DA_VERSAO.md).

### Community-driven, no maintenance commitment

Feel free to use, modify, fork and improve the project's own work with your preferred tools or AI. No attribution is required for our own contributions. There is no commitment to ongoing maintenance, issue responses or individual fixes. Respect third-party rights. See [reuse](REUSE.md) and [credits](CREDITS.md).

Unofficial fan project; a legitimate copy of the game is required. Not affiliated with Nintendo or Intelligent Systems.
