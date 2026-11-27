# Installing the Brazilian Portuguese patch

The patch replaces US English text with Brazilian Portuguese. The reference game version is **1.0.0**. Download `Fire_Emblem_Fortunes_Weave_PTBR_v1.0.0-RC1.zip` from the release's **Assets** section. [Open the release](https://github.com/ZinthosFett/Fire-Emblem-Fortunes-Weave-PT-BR/releases/tag/v1.0.0-rc.1)

## Install through the game's mod folder

1. Extract the contents of the ZIP into a folder named `FEFW_PTBR`.
2. In Eden or another compatible emulator, open the game's mod folder. The option may be called **Open Mod Data Location** or **Open Mod Folder**.
3. Copy `FEFW_PTBR` into the game's mod folder. If you are updating the same installation, accept file replacement. Disable other translations that use the same files.
4. Enable the mod, select **English (US)** in the game or the emulated system's language settings, and launch the game.

```text
Game mod folder/
└── FEFW_PTBR/
    └── romfs/
        └── Msg/
            └── USen/
                └── *.msbt.zst
```

## Install in an extracted RomFS

1. Close the game and back up `Msg/USen/` in the destination RomFS.
2. Open `romfs/Msg/USen/` in the extracted ZIP and copy the 522 `.msbt.zst` files into the destination RomFS's `Msg/USen/` folder.
3. Accept replacement of the matching files. Launch the game in the environment that uses the modified RomFS and select **English (US)**.

## Replace a different language

In your RomFS, find the exact name of the target language's folder under `Msg/`. In your copy of the patch, rename only `USen` to match that folder, including capitalization. After installing, select the corresponding language. Compatibility depends on the game resources and version.

## Troubleshoot or uninstall

If text still appears in English, check the `FEFW_PTBR/romfs/Msg/USen/` path, the mod toggle, and the selected language. Disable conflicting translations and restart the game. Performance mods can coexist if they use different files.

To uninstall, disable or remove the mod. If you installed it in an extracted RomFS, restore your backup.

[English README](../README.en.md) · [Português](pt-br.md) · [RC1 limitations](../versoes/v1.0.0-rc.1/limitacoes.md)
