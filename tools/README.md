# Ferramentas / Tools

Ferramentas para colaboradores, não necessárias para jogar. / Contributor tools only; not required to play.

- `validar_e_exportar.py`: novo utilitário offline para validar um ZIP de tradução contra MSBT originais locais e opcionalmente exportar pares de mensagens em JSONL, incluindo bytes hex para controles. / New offline utility to validate a translation ZIP against local original MSBT resources and optionally export message pairs as JSONL with raw hex controls.
- `fe_gender_patcher.py`: ferramenta histórica experimental BAT23, também fornece funções MSBT/Zstandard. O CLI original exige a estrutura histórica `FEFW/saida/romfs/Msg/USen`; leia o código e adapte a entrada local antes de usar. O formato de gênero é inferido; teste no jogo. / Historical experimental BAT23 tool; original CLI expects the old archive layout. Read/adapt before use; test runtime behavior.
- `trava_terminologia_v22.py`: catálogo de regras e funções de auditoria. / Historical terminology rules and audit functions.
- `revisar_codex_cenas_low_agrupado_v22.py`, `validar_base_zip.py`: referência histórica, não motor certificado para o CRIVO 5.2. Dependem de dados e configuração do projeto antigo. / Historical references, not a certified CRIVO 5.2 engine; require old project data and configuration.
- `historico/`: documentação original das ferramentas. / Original tool documentation.

Python 3.10+; `python -m pip install -r tools/requirements.txt` (or use locally installed `zstd` for the offline decoder). Do not run historical scripts against your only copy. Some invoke Codex and consume usage. No credentials, source dumps, caches or executable game files are included.

Exemplos / Examples (run from repository root):

```sh
python tools/validar_e_exportar.py --zip /path/to/translation.zip --english /path/to/local/USen
python tools/validar_e_exportar.py --zip /path/to/translation.zip --english /path/to/local/USen --jsonl local_pairs.jsonl
```

O JSONL inclui textos e bytes do jogo: mantenha-o local, não publique o corpus. / The JSONL contains game text and bytes: keep it local, do not publish the corpus.

A validação offline não verifica qualidade semântica, todos os controles dinâmicos ou funcionamento no jogo. / Offline validation does not establish semantic quality, every dynamic control behavior or in-game operation.
