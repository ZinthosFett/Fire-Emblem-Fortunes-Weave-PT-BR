# Ferramentas / Tools

## Validar a estrutura do patch / Validate patch structure

`validar_e_exportar.py` confere os arquivos do patch contra a pasta `USen` da sua RomFS extraída. O argumento opcional `--jsonl` exporta pares de mensagens em inglês e português, com os bytes dos controles em hexadecimal. Guarde esse arquivo no seu ambiente local.

`validar_e_exportar.py` compares the patch files against the `USen` directory from your extracted RomFS. The optional `--jsonl` argument exports paired English and Portuguese entries, including raw control bytes in hexadecimal. Keep this file in your local workspace.

Com Python 3.10 ou superior, execute a partir da raiz do repositório. With Python 3.10 or newer, run from the repository root.

```sh
python -m pip install -r tools/requirements.txt
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen
python tools/validar_e_exportar.py --zip path/to/translation.zip --english path/to/USen --jsonl local_pairs.jsonl
```

O validador usa o módulo MSBT/Zstandard de `fe_gender_patcher.py`, que importa `trava_terminologia_v21.py`. Use os testes no jogo para avaliar a renderização e o comportamento dos controles. / The validator uses the MSBT/Zstandard routines in `fe_gender_patcher.py`, which imports `trava_terminologia_v21.py`. Check rendering and control behavior in the game. [Validação técnica / Technical validation](../docs/revisao/validacao-tecnica.md)

## Scripts históricos / Historical scripts

O patcher de gênero experimental está em `fe_gender_patcher.py`. O CLI espera a estrutura histórica `FEFW/saida/romfs/Msg/USen` em seu ZIP de entrada. / The experimental gender patcher is in `fe_gender_patcher.py`. Its CLI expects the historical `FEFW/saida/romfs/Msg/USen` layout in the input ZIP.

A pasta [historico](historico/) contém o revisor do BAT22, a trava terminológica v22 e o antigo validador de ZIP. Para rodar o revisor, prepare uma cópia de trabalho com os dados locais e os nomes de arquivo esperados pelo script. A tabela indica onde encontrar cada material. / The [historico](historico/) folder holds the BAT22 reviewer, v22 terminology rules, and the previous ZIP validator. To run the reviewer, prepare a working copy with local data and the expected file names.

| Arquivo esperado / Expected name | Material no repositório / Repository file |
| --- | --- |
| `PROMPT_CRIVO_CANONICO.txt` | [crivo-1.txt](../revisao/prompts/crivo-1.txt) |
| `PROMPT_CRIVO_CANONICO_2_0.txt` | [crivo-2.txt](../revisao/prompts/crivo-2.txt) |
| `GLOSSARIO.txt` | [glossario.txt](../revisao/terminologia/glossario.txt) |
| `DOMINIOS_AUTORIZADOS.txt` | [dominios-autorizados.txt](../revisao/fontes/dominios-autorizados.txt) |

Os guias originais descrevem os pacotes BAT da época. / The original guides describe the BAT packages in use at the time. [BAT19](historico/guias/bat-19.md) · [BAT22](historico/guias/bat-22.md) · [Domínios e crivos](historico/guias/dominios-e-crivos.txt)
