# Como instalar a tradução PT-BR

O patch substitui os textos do inglês (EUA) por português brasileiro. A versão de referência do jogo é **1.0.0**. Baixe o arquivo `Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip` na seção **Assets** da release. [Abrir a release](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/tag/v1.0.0-rc.1)

## Instalar pela pasta de mods

1. Extraia o conteúdo do ZIP em uma pasta chamada `FEFW_PTBR`.
2. No Eden ou em outro emulador compatível, abra a pasta de mods do jogo. A opção pode se chamar **Open Mod Data Location** ou **Open Mod Folder**.
3. Copie `FEFW_PTBR` para a pasta de mods. Se estiver atualizando a mesma instalação, aceite substituir os arquivos existentes. Desative outros mods de tradução que usem os mesmos arquivos.
4. Ative o mod, selecione **English (US)** no jogo ou nas configurações de idioma do sistema emulado e inicie o jogo.

```text
Pasta de mods do jogo/
└── FEFW_PTBR/
    └── romfs/
        └── Msg/
            └── USen/
                └── *.msbt.zst
```

## Instalar em uma RomFS extraída

1. Feche o jogo e faça backup da pasta `Msg/USen/` da RomFS de destino.
2. No ZIP extraído, abra `romfs/Msg/USen/` e copie os 522 arquivos `.msbt.zst` para a pasta `Msg/USen/` da RomFS de destino.
3. Aceite a substituição dos arquivos correspondentes. Abra o jogo no ambiente que usa a RomFS modificada e selecione **English (US)**.

## Usar a tradução no lugar de outro idioma

Na sua RomFS, identifique o nome exato da pasta do idioma desejado dentro de `Msg/`. Na cópia do patch, renomeie apenas `USen` para o nome dessa pasta, respeitando maiúsculas e minúsculas. Depois da instalação, selecione o idioma correspondente. A compatibilidade depende dos recursos e da versão do jogo.

## Resolver problemas ou desinstalar

Se o jogo continuar em inglês, confira o caminho `FEFW_PTBR/romfs/Msg/USen/`, a ativação do mod e o idioma selecionado. Desative mods de tradução concorrentes e reinicie o jogo. Mods de desempenho podem coexistir se usarem arquivos diferentes.

Para desinstalar, desative ou remova o mod. Se você instalou em uma RomFS extraída, restaure o backup.

[Voltar ao README](../../README.md) · [English](en.md) · [Limitações da RC1](../versoes/v1.0.0-rc.1/limitacoes.md)
