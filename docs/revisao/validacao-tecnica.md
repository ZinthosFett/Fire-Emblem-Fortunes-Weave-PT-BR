# Validação técnica / Technical validation

## Português

A preparação da RC1 comparou os 522 arquivos MSBT.ZST com os originais locais. Foram conferidos a descompactação, os rótulos LBL1, as contagens TXT2 e a igualdade das seções não textuais. A auditoria registrou 16.725 entradas sem conteúdo linguístico idênticas às originais. Cinco casos de ordenação de controles ficaram pendentes de teste no jogo.

| Indicador | Total |
| --- | ---: |
| Arquivos MSBT.ZST | 522 |
| Entradas de mensagens | 81.102 |
| Entradas textuais | 64.377 |
| Entradas sem conteúdo linguístico | 16.725 |

O ZIP passou na verificação de CRC. Cada arquivo de tradução corresponde, byte a byte, à base consolidada. Os frames Zstandard registram explicitamente o tamanho descompactado e usam o formato sem checksum adicional. O nível 19 é o parâmetro histórico de reconstrução.

Nesta reorganização, a verificação estrutural foi repetida com o validador offline. Os testes de renderização, comportamento dos controles e compatibilidade continuam a depender de execução no jogo. [Ferramentas](../../tools/README.md) · [Manifesto dos arquivos](../versoes/v1.0.0-rc.1/manifesto-sha256.json) · [SHA-256 do ZIP](../versoes/v1.0.0-rc.1/sha256sums.txt)

## English

For RC1, all 522 MSBT.ZST files were compared with local English originals. The checks covered decompression, LBL1 labels, TXT2 counts, and identical non-text sections. The audit recorded 16,725 byte-identical non-linguistic entries and flagged five control-order cases for in-game testing.

| Metric | Total |
| --- | ---: |
| MSBT.ZST files | 522 |
| Message entries | 81,102 |
| Text entries | 64,377 |
| Non-linguistic entries | 16,725 |

The ZIP passed CRC validation. Each translation file matches the consolidated base byte for byte. Zstandard frames explicitly record decompressed size and use the format without an additional checksum. Level 19 is the historical reconstruction setting.

The structural checks were run again with the offline validator for this reorganization. Rendering, control behavior, and compatibility still require in-game testing. [Tools](../../tools/README.md) · [File manifest](../versoes/v1.0.0-rc.1/manifesto-sha256.json) · [ZIP SHA-256](../versoes/v1.0.0-rc.1/sha256sums.txt)
