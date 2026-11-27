# Instalação rápida — Português (Brasil)

A tradução substitui o inglês (USen) por português brasileiro. Não é necessário alterar o executável do jogo, instalar Python, usar IA ou executar qualquer BAT. Use uma cópia legítima do jogo; a base de referência é 1.0.0.

## Método 1 — Pasta de mods do emulador (recomendado)

1. Baixe o ZIP da tradução na aba Releases e extraia tudo em uma pasta chamada `FEFW_PTBR`.
2. No Eden ou em emulador compatível, clique com o botão direito no jogo e abra a pasta de mods (Open Mod Data Location / Open Mod Folder; o nome depende do emulador).
3. Copie a pasta `FEFW_PTBR` para dentro da pasta de mods do jogo. Se já houver uma tradução instalada, remova ou desative a versão antiga; se estiver atualizando a mesma pasta, aceite substituir os arquivos existentes.
4. Confirme que o mod está habilitado, selecione English / English (US) como idioma do jogo (ou idioma do sistema emulado, conforme o emulador) e abra o jogo. Os textos serão exibidos em português.

Estrutura correta na pasta de mods:

    <pasta de mods do jogo>/
      FEFW_PTBR/
        romfs/
          Msg/
            USen/
              *.msbt.zst

Não deixe `romfs/romfs`, nem `FEFW_PTBR/FEFW_PTBR/romfs`. O ZIP não é para ser instalado como atualização NSP. Os TXT são apenas instruções.

## Método 2 — Substituir arquivos de uma RomFS já extraída

Para quem já utiliza os arquivos do jogo extraídos ou uma pasta RomFS de substituição existente:

1. Faça backup da pasta `romfs/Msg/USen` original. Feche o jogo.
2. Extraia o ZIP da tradução e copie a pasta `romfs` sobre a RomFS de destino, mesclando as pastas. Ou copie os 522 arquivos de `romfs/Msg/USen/` diretamente para a pasta `Msg/USen/` da RomFS extraída.
3. Quando o Windows perguntar, escolha **Substituir os arquivos no destino**. Não apague outros arquivos do jogo; substitua apenas os arquivos correspondentes da tradução.
4. Use a RomFS modificada no seu ambiente compatível e selecione o inglês no jogo/sistema emulado. Não tente copiar a pasta diretamente para dentro de um NSP/XCI fechado.

## Quero substituir outro idioma, e não o inglês

A pasta `USen` é o idioma que será substituído. Se preferir preservar o inglês, consulte a estrutura `Msg` da sua própria RomFS e identifique o nome exato da pasta do idioma que deseja substituir. Renomeie `USen` **na cópia da tradução** para esse nome (mantenha a capitalização). Instale pelo método 1 ou 2, usando esse novo destino, e selecione o idioma correspondente no jogo ou sistema emulado.

Isso não adiciona um novo idioma ao menu: apenas redireciona os textos de um idioma existente. O pacote foi preparado para USen; outras localizações precisam ter recursos e versão compatíveis. Teste antes de continuar e mantenha backup. Não renomeie `Msg` nem os arquivos `.msbt.zst`.

## Se ainda aparecer em inglês

Feche e reabra o jogo; confira se o mod está ativado, se a pasta romfs está no nível certo e se o idioma selecionado corresponde à pasta. Desative outras traduções que alteram os mesmos arquivos. A tradução não inclui patch de FPS. Mods de desempenho podem coexistir se não sobrescreverem os mesmos recursos. Para desinstalar, desative/remova o mod (método 1) ou restaure seu backup (método 2). Outras versões do jogo, idiomas e ambientes não foram certificados integralmente.
