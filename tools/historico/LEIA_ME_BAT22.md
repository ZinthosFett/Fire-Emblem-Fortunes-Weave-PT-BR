# Fire Emblem: Fortune's Weave — BAT 22 / auditoria de terminologia fixa

## Instalação sem perder resultados

1. Pare qualquer BAT de revisão com Ctrl+C; não execute dois revisores ao mesmo tempo.
2. Extraia **todos os arquivos deste ZIP** diretamente em `C:\FEFW`. **Não apague nem substitua** as pastas `ingles`, `ptbr`, `saida`, `relatorios`, `backups`, o `GLOSSARIO.txt` ou os dois prompts.
3. Para executar **sem franquia do Codex**, rode no PowerShell:

```powershell
cd C:\FEFW
.\22_AUDITAR_TRAVAS_FIXAS_SEM_CODEX.bat
```

A auditoria lê `ingles\*.msbt.zst`, `saida\romfs\Msg\USen\*.msbt.zst`, os arquivos `*.estado.json`, os CSVs de revisão e o glossário aprovado. **Não abre o Codex, não gasta tokens de IA e não altera nenhum MSBT, cache ou checkpoint.** O auditor aborta em caso de hash divergente, estado ausente ou original inglês faltando, em vez de mostrar um relatório falsamente completo.

Relatórios produzidos em `C:\FEFW\relatorios\TERMINOLOGIA_BAT22\`:

- `CATALOGO_REGRAS_CANONICAS.csv`: ordem de prioridade, EN, PT-BR, decisão e origem;
- `OCORRENCIAS_VERIFICADAS.csv`: todas as ocorrências inglesas dos nomes monitorados, com o PT atual, rótulo LBL1 e veredito;
- `PENDENCIAS_NOMES_FIXOS.csv`: somente divergências ou suspeitas para conferência humana;
- `PROBLEMAS_INTEGRIDADE.csv`: erros de integridade (nenhuma revisão é regravada);
- `RESUMO.json`: arquivos, entradas, tipos e contagem dos alertas.

`CATALOGO_TRAVAS_FIXAS_BAT22.csv` também acompanha o ZIP para inspeção sem abrir código. É uma exportação, **não uma planilha que controla o BAT**. A fonte de verdade fica **embutida** em `trava_terminologia_v22.py`, chamado automaticamente pelos BATs. Para mostrar a lista no terminal sem iniciar a auditoria, execute `22_LISTAR_TERMOS_FIXOS_SEM_CODEX.bat`.

## Retomada da revisão (somente quando o Codex voltar)

```powershell
cd C:\FEFW
.\22_REVISAR_522_SOL_LOW_TRAVAS_FIXAS_AUTO_RETOMADA.bat
```

Ordem do BAT22:

1. Confere se todos os scripts, o glossário, os prompts e domínios existem.
2. Faz backup de **toda a saída e relatórios atuais** em `C:\FEFW\backups`, escreve manifesto de SHA256 de cada arquivo e valida ZIP/CRC. Havendo um backup idêntico validado, o reutiliza. Quando houver resultados novos, produz outro backup antes de continuar.
3. Roda a auditoria de nomes offline; se houver problema de integridade, para sem chamar IA. **Alertas de terminologia não interrompem o processamento dos demais arquivos nem são corrigidos silenciosamente.**
4. Continua no mesmo `gpt-6-sol`, `low`, CRIVO CANÔNICO + 2.0, 40 decisões por chamada, oito domínios autorizados, cache e agrupamento do BAT19/20/21. As instruções enviadas ao Codex **não foram alteradas**, de modo que o cache antigo continua compatível.
5. Antes de aplicar qualquer nova **CORREÇÃO** sugerida, impede que uma grafia aprovada **presente no texto anterior** seja retirada, que uma variante expressamente proibida seja introduzida ou que um **rótulo inglês isolado** receba um novo nome divergente. Mantém o texto anterior, registra a alteração bloqueada e marca pendência de revisão manual. **Nunca reprocessa os arquivos concluídos apenas por causa de um alerta.**
6. Se houver saída existente sem checkpoint válido, aborta em vez de sobrescrever.

## Política de nomenclatura, em ordem

1. O texto inglês efetivo e seu referente determinam o que é nome próprio versus palavra comum.
2. O `GLOSSARIO.txt` aprovado estabelece traduções fixas dos termos já decididos.
3. Para nomes confirmados oficialmente, preserva a grafia da Nintendo brasileira (`Cai`, `Dietrich`, `Theodora`, `Leda`, `Balor`, `Fortuna`, `Dagsion`, `Dagda`).
4. Wikis e sites comunitários ajudam a identificar referentes, não substituem o glossário nem impõem tradução de títulos.
5. Termos que **dependem de contexto** (`Windstorm`, `Salamander`, `Arc`) **não** recebem trava fixa; caso ambíguo vai à revisão humana.
6. A grafia do português `parálogo` é aprovada. `paralogo` fica como erro ortográfico para auditoria e bloqueio de novas introduções.

**Conjunto fixo:** 14 regras do glossário que não estão marcadas como condicionais e 8 nomes oficiais, total 22. As 14 regras incluem traduções como `Answerer's Cry → Grito do Answerer`, `Kalla's Bow → Arco de Kalla`, `Bloodletting → Sangria` e `Thoron Gauntlet → Manopla Thoron`; as demais determinam preservação do nome em inglês. A auditoria não transforma a presença isolada de uma palavra em prova automática de referente: em frases longas, a ausência do termo gera alerta contextual, não substituição.

## Testes e limites

Testei com uma cópia dos **97 arquivos concluídos** de `saida.zip` e `relatorios.zip` anteriormente enviados, além dos originais ingleses da mesma base: 27.777 entradas, 1.693 ocorrências de termos fixos, **zero alertas detectados por essas 22 regras nessa cópia**. Isso não prova que todos os nomes do jogo estão corretos, nem garante o estado dos arquivos que você gerou depois daquele ZIP.

Testes adicionais: 97 arquivos preservados ao iniciar o revisor com Codex simulado (zero chamadas), bloqueios simulados de `Answerer`, `Cai` e `Arco de Kalla`, detecção de `Cai → Kai` em saída MSBT deliberadamente adulterada, rejeição de SHA incompatível, criação de backup íntegro e reutilização de backup idêntico. **Nenhuma chamada real autenticada ao Codex foi feita.**

O BAT22 não faz correções retroativas automaticamente e não prova que uma paráfrase sem o nome é errada. Ele reduz regressões e produz a lista de casos que precisam de verificação contextual no final.
