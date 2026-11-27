# BAT 19 — Fire Emblem: Fortune's Weave PT-BR — Sol Low agrupamento semântico

## Objetivo

Reduzir chamadas repetitivas ao Codex sem alterar os dois CRIVOs, o glossário, a lista de fontes permitidas, o modelo `gpt-6-sol`, o raciocínio `low`, os limites de até 40 decisões por chamada, a estrutura MSBT ou os relatórios existentes.

**Importante:** não substitui o trabalho linguístico. O agrupamento foi verificado tecnicamente, mas não foi possível medir a economia real da franquia nem avaliar editorialmente as respostas reais do Sol Low. Não há garantia de término em uma semana.

## Como instalar (Windows / PowerShell)

1. **Interrompa o BAT atual com `Ctrl+C`**, preferencialmente após um `bloco N: ... decisões` ou durante a espera por quota. Não deixe dois BATs em paralelo.
2. Faça backup de `C:\FEFW\relatorios` e `C:\FEFW\saida`. Os ZIPs enviados ao ChatGPT podem servir como uma cópia adicional, mas preserve também os dados locais mais recentes.
3. Extraia **todo o ZIP do BAT 19 diretamente em `C:\FEFW`**. Não exclua nem substitua as pastas `ingles`, `ptbr`, `relatorios`, `saida`. Não modifique os arquivos dos CRIVOs, `GLOSSARIO.txt` ou `DOMINIOS_AUTORIZADOS.txt`.
4. No PowerShell:

```powershell
cd C:\FEFW
.\19_REVISAR_522_SOL_LOW_AGRUPAMENTO_SEMANTICO_RETOMADA.bat
```

O BAT 18 original e os programas anteriores continuam intactos; a versão nova tem outros nomes de arquivo.

## O que é agrupado

- **Guide, Tutorial, Tips, Library:** une título `_t` e corpo `_m...` quando o identificador LBL1 comprova que pertencem ao mesmo tópico; reúne tópicos independentes em uma chamada. Não apresenta tópicos diferentes como diálogo.
- **LikesDislikes:** reúne reações curtas por categoria e variante (likes, dislikes, strengths; `m01`, `m02` etc.) preservando o personagem de cada entrada.
- **Levelup:** reúne falas isoladas de subida de nível/nível máximo/habilidades por personagem, sem combinar variantes narrativas de um personagem.
- **LG_1_Mxx, LG_2_Mxx, LG_3_Mxx e LG_Months_Common:** junta a fala `LGV` e sua resposta `LGA` para o mesmo evento, local/personagem e fase, preservando a ordem original interna. Só depois combina interações independentes do mesmo arquivo.
- **SubQuest:** junta o contexto disponível dos rótulos `LGV/LGA` de uma mesma missão, inclusive ramificações `Bxx`, e agrupa missões diferentes com separadores de contexto explícitos. Missões longas permanecem separadas por blocos de até 40 decisões, mantendo o contexto da missão sempre que couber.
- **SubLobby, Shop e SUP:** agrupa por local/interação e separa unidades independentes.
- **Arena_Train, Bird, GiftReaction e Gmap:** mantém as otimizações dos BATs 16/17/18, sem alterar sua classificação.
- **Cenas de história EV/SC/BD:** a lógica de janelas e a relação contexto/alvos é **idêntica** à do BAT 18. Cenas extensas, entradas sem identificador suficiente e grupos não reconhecidos permanecem no processamento anterior.

**Atenção:** números como `70 grupos sem cena completa` vêm do diagnóstico antigo das janelas LBL1. O novo agrupador consegue reconstruir *alguns* pares título/corpo pelos rótulos, mas não deve fingir possuir contexto inexistente em outras entradas. Os casos duvidosos continuam exigindo `PENDENTE_REVISAO_MANUAL`.

## Retomada e arquivos já revisados

- Não reprocessa arquivos completos já reconhecidos mediante SHA do `saida\romfs\Msg\USen\...`, status e prompts originais.
- Lê checkpoints LOW/MEDIUM/HIGH já pagos dos BATs 13, 15, 16, 17, 18 (e agora BAT 19), desde que os hashes de conteúdos, instruções, domínios e modelo correspondam.
- No meio de um arquivo interrompido, recupera as decisões já gravadas; planeja chamadas apenas para as entradas ainda sem decisão válida.
- O novo programa **não renomeia** os arquivos de `saida` e `relatorios` e mantém o registro de horário e tokens por chamada no CSV existente.
- Ao interromper durante uma chamada ao Codex, a resposta daquela chamada só é aproveitada se tiver sido completamente validada e gravada. Chamadas que falharem podem consumir franquia mesmo sem produzir decisão registrada.

## Auditoria dos arquivos enviados em 15/11/2026

A inspeção de `relatorios.zip` e `saida.zip` mostrou:

- **97 de 522 arquivos completos**; **27.777 entradas** nesses arquivos.
- **4.527 traduções efetivamente alteradas**, **403 pendências manuais**.
- Todos os 97 MSBT.ZST do `saida.zip` passaram em SHA versus `estado.json`, quantidade de mensagens, tamanho explícito do quadro Zstandard, manutenção das seções não textuais e conferência de alterações versus status do relatório.
- O `Guide.msbt.zst` (arquivo 98) estava **incompleto**; o relatório de uso já contém 14 chamadas com tokens aferidos nele. Ao testar uma cópia dos mesmos caches, o BAT 19 recuperou **15 decisões pagas** e previu **2 chamadas novas** para as 74 decisões restantes (a depender do avanço local posterior ao ZIP enviado).

## Estimativas de chamadas para a revisão total sem cache

| Arquivo | BAT 18 | BAT 19 |
|---|---:|---:|
| Guide | 75 | 5 |
| Tutorial | 257 | 11 |
| LikesDislikes | 536 | 16 |
| Levelup | 227 | 88 |
| SubQuest | 385 | 34 |
| LG_1_M07 | 192 | 10 |
| SubLobby | 131 | 23 |
| Shop | 96 | 4 |

- Conjunto todo: **8.005 → 3.294 chamadas** (redução **4.711 / 58,9%**).
- Apenas os **425 arquivos ainda não concluídos no ZIP enviado**: **7.249 → 2.538 chamadas** (redução **4.711 / 65,0%**), estimadas antes de considerar as decisões cacheadas nos arquivos incompletos.

**Essas estimativas são quantitativos de lotes, não tokens reais nem porcentagem de quota.** O consumo por chamada varia e o modelo pode precisar repetir uma tentativa por erro, limite ou resposta inválida. Cenas narrativas não foram compactadas.

Veja também `ESTIMATIVA_BAT19_522.csv` para estimativas por arquivo.

## Validação executada

1. Planejamento com os pares EN/PT reais dos **522 arquivos**: todos os índices elegíveis cobertos exatamente uma vez, sem omissão ou duplicação. Confirmada equivalência completa das janelas EV/SC/BD nos arquivos narrativos.
2. Teste de retomada usando os `relatorios.zip` e `saida.zip` **reais**: os 97 arquivos completos foram reconhecidos e ignorados; Guide começou no arquivo 98 e recuperou 15 decisões antigas.
3. Teste de cache do próprio BAT 19 com Codex *simulado*: interrompeu após um lote, reiniciou e recuperou esse lote sem nova chamada.
4. Testes de processamento simulado de `Tutorial`, `LikesDislikes`, `LG_1_M07` e `SubQuest`: nenhuma entrada elegível perdida, relatórios gerados e saídas `.msbt.zst` preservadas **byte a byte** quando o simulador determinou `MANTER` para tudo.
5. Não foi executado Codex real nesta validação. O simulador é apenas um teste técnico da automação, **não** traduz ou revisa qualquer fala.

## Logs de consumo

- `relatorios\USO_TOKENS_POR_CHAMADA.csv`: início, fim, tokens e status das tentativas.
- `relatorios\USO_TOKENS_POR_ARQUIVO.csv`: consumo acumulado por arquivo desde o início da medição; não inclui consumos antigos sem logs.
- `relatorios\CONTROLE_EXECUCAO.json`: checkpoint geral de execução.
- `relatorios\cache\<arquivo>`: decisões concluídas e validadas.

## Cuidados

- Não use `--reprocessar`: ele ignora caches e pode desperdiçar toda a cota.
- Não use `--simular` sobre seus diretórios oficiais: esse modo gera respostas de validação e **não** revisão editorial.
- Não mexa nos arquivos de prompts, glossário ou domínios; isso pode invalidar hashes de retomada.
- Se o BAT 19 apresentar qualquer erro, mantenha os arquivos existentes e encaminhe o trecho de log que contém o erro.
