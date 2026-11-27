# CRIVOS CANÔNICOS — Metodologia / Canonical Review Methodology

## Português

A metodologia é cumulativa: cada crivo acrescenta verificações sem invalidar correções anteriores sem evidência. O objetivo é melhorar o significado e o contexto, não reescrever por preferência. A IA é usada para interpretação; Python para extração, identificação dos IDs, comparações binárias, compactação, validação e controle de progresso.

| Etapa | Processo e cobertura documentada |
|---|---|
| CRIVO 1.0 | Comparar inglês e PT-BR individualmente; identificar significado, tom, falante, destinatário, referente, contexto anterior/posterior. Preservar nomes, tags e restrições de interface. Ver prompt original. |
| CRIVO 2.0 | Procedimento individual MANTER/ALTERAR/PENDENTE com justificativa específica, glossário obrigatório e fontes externas restritas, quando necessárias. Os CRIVOS 1–2 registraram 737 alterações na consolidação histórica de 14 lotes. |
| CRIVO 3.0 | Triagem de 2.865 IDs, aprofundamento de referentes, concordância, gênero, número e consistência canônica. 15 lotes, 568 mudanças consolidadas. |
| CRIVO 4.0 | BAT28: triagem computacional/assistida de 64.377 entradas textuais, 1.895 sinalizadas, 10 lotes. 629 mudanças em 249 arquivos. Decisões detalhadas disponíveis para os seis primeiros lotes; os quatro últimos têm comprovação binária, mas não relatórios individuais completos. |
| CRIVO 5.0 | Auditoria residual independente da base 4: 522 arquivos, 81.102 entradas estruturalmente verificadas; 199 textos avaliados semanticamente, 188 corretos, 4 altos, 2 médios, 5 inconclusivos. |
| CRIVO 5.1/5.2 | Diretriz de continuidade integral, aplicação das correções em cópia, checkpoints, validação e controle dos IDs restantes. Trabalho posterior parcial, não incluído no pacote CRIVO 4.0. |

### Procedimento recomendado para novas revisões

1. Obtenha localmente os MSBT originais da sua própria cópia do jogo e a tradução desta versão. Nunca distribua os dumps junto ao repositório.
2. Use o rótulo LBL1 e o índice para parear entradas. Conserve hashes da mensagem EN e PT avaliada. Separe mensagens vazias, tags e controles sem conteúdo linguístico dos textos reais; descrições de habilidades e itens são textos traduzíveis.
3. Em diálogos, leia as falas anteriores e posteriores em EN/PT e a cena inteira quando necessário; identifique falante, destinatário, referente, rota narrativa, hierarquia, emoções e relações. Proximidade de índices sozinha não prova continuidade.
4. Compare sentido, omissões, negações, causalidade, perguntas, ironia, voz, registro e naturalidade. Preserve as escolhas corretas; não reescreva por gosto. Priorize o texto original, o glossário, fontes oficiais e referências especializadas; não invente consulta ou contexto. Veja a política histórica de fontes.
5. Verifique gênero do falante e referente, número, concordância, variantes e Eshmel. Use seletor binário apenas quando realmente dependente da escolha de Eshmel e tecnicamente suportado. Para gênero fixo, corrija pelo contexto. Não presuma singular ou plural de “you”.
6. Em mecânicas, confira agente/alvo, condição, efeito, valor, probabilidade, duração, momento, exceções, dano causado/recebido e ação opcional/automática. Não invente a base de cálculo. Compare nomes e descrições de itens e habilidades, menus e tutoriais, mapa e diálogo, objetivos e condições de vitória/derrota.
7. Registre decisão individual MANTER, CORRIGIR ou INCONCLUSIVO, com evidência específica, variantes e contexto. Corrija somente problemas comprovados em cópia de trabalho. Consulte as versões anteriores para detectar regressões e registre antes/depois. Mantenha dúvidas sem prova abertas.
8. Reconstrua apenas o TXT2 quando apropriado; preserve LBL1, seções não textuais, controles, placeholders, glifos, seletores e argumentos. Compactação padrão Zstandard nível 19 com tamanho explícito, sem checksum. Não grave valores diagnósticos como números literais. Compare bytes das mensagens não autorizadas, valide offsets, contagens e round-trip.
9. Processe lotes adaptativos por cena, valide respostas e registre checkpoint. IDs apenas fornecidos como contexto não contam como revisados. A fila é o conjunto de IDs textuais menos decisões válidas. Triagem automatizada não é revisão semântica. Teste no jogo destaques, gênero, número, menus, janelas, controles e compatibilidade.

### Proveniência e limites

O acervo reúne os prompts originais dos CRIVOS 1 e 2, o glossário, o catálogo de travas e a política de fontes. Os registros históricos e as auditorias serviram de base para descrever as etapas posteriores. Os CRIVOS 1–4 somaram 39 lotes e 1.934 alterações acumuladas, com possíveis revisões do mesmo ID em etapas diferentes. A amostra semântica documentada do CRIVO 5 cobre 199 entradas. A RC1 usa a base consolidada do CRIVO 4. [Materiais de revisão](../../revisao/README.md) · [Limitações da RC1](../versoes/v1.0.0-rc.1/limitacoes.md)

## English

The cumulative methodology adds layers of verification while retaining prior valid decisions. AI assists linguistic interpretation; Python handles extraction, identifiers, binary comparisons, compression, validation and checkpoints.

| Stage | Documented process and coverage |
|---|---|
| Canonical Review 1.0 | Individual EN/PT comparison; speaker, addressee, referent, adjacent dialogue, meaning and tone; preserve names, markers and interface constraints. |
| Canonical Review 2.0 | Explicit individual KEEP/CHANGE/PENDING decisions with contextual evidence, glossary and restricted references. Stages 1–2 recorded 737 cumulative changes across 14 historical batches. |
| Canonical Review 3.0 | 2,865 flagged IDs; deeper contextual, canonical, gender and number analysis. 15 batches, 568 consolidated changes. |
| Canonical Review 4.0 | BAT28 screening of 64,377 textual entries, 1,895 flagged, 10 batches, 629 changes across 249 files. Individual decision records are available for the first six batches; the last four are supported by binary integration records, not complete per-entry reports. |
| Canonical Review 5.0 | Full structural audit of 522 files / 81,102 entries. Targeted semantic review of 199 messages: 188 correct, 4 high, 2 medium, 5 inconclusive. |
| Canonical Review 5.1/5.2 | Intended continuous full review with immediate verified edits in a working copy and resumable checkpoints. Subsequent partial work is not included in this CRIVO 4 package. |

### Suggested workflow for contributors

1. Obtain original MSBT resources locally from your own legitimate copy. Do not upload original dumps. Pair messages by file, LBL1 label and index; record EN/PT hashes. Separate truly non-linguistic entries from gameplay text.
2. Read neighboring EN and PT dialogue, expand to the full scene when necessary and identify speakers, addressees, referents, route, relationships and tone. Adjacent indices alone do not prove scene continuity.
3. Check meaning, omissions, negation, cause, timing, questions, humor and naturalness. Consult the original and glossary first, then official and specialist references if needed. Never invent evidence. Avoid needless stylistic edits.
4. Check gender, number, agreement and all branches. Use dynamic gender selectors only for genuinely player-choice-dependent references to Eshmel where supported. Resolve fixed-gender characters from context. Do not assume English “you” is singular or plural.
5. For mechanics, compare actor, target, activation, effect, value, probability, duration, timing and exceptions; distinguish dealt/received damage and optional/automatic actions. Cross-check menu labels, tutorials, item/skill pairs, map names and mission conditions.
6. Record individual KEEP, CORRECT or INCONCLUSIVE decisions with specific evidence, variants, context and historical rationale. Apply only supported changes in a working copy, retain uncertainty, and investigate regressions.
7. Preserve MSBT non-text sections, labels, message order, controls, dynamic arguments and glyphs. Rebuild TXT2 safely and use Zstandard level 19 with explicit decompressed size and no checksum. Validate all unaffected messages and round-trip results. Never write diagnostic values as literal replacements.
8. Use adaptive scene-aware batches and checkpoints. Only valid individual decisions count as coverage, not contextual messages or automated screening. Test rendering, dynamic controls and compatibility in-game.

The archive contains the original Portuguese prompts for Reviews 1–2, the glossary, the terminology rules, and the source policy. Later stages are described using historical records and audits. Reviews 1–4 covered 39 batches and recorded 1,934 cumulative changes, which can include repeated edits to the same ID. The documented semantic sample for Review 5 covers 199 entries. RC1 uses the consolidated Review 4 base. [Review materials](../../revisao/README.md) · [RC1 limitations](../versoes/v1.0.0-rc.1/limitacoes.md)
