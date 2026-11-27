# Quick installation — English

This patch replaces US English (USen) text with Brazilian Portuguese. No Python, AI, BAT scripts or executable modifications are required. Use a legitimate game copy; the reference base is version 1.0.0.

## Method 1 — Emulator mod folder (recommended)

1. Download the translation ZIP from Releases and extract it into a folder named `FEFW_PTBR`.
2. In Eden or a compatible emulator, right-click the game and open its mod data folder (Open Mod Data Location / Open Mod Folder; menu names may vary).
3. Copy the `FEFW_PTBR` folder into the game's mod folder. Disable or remove an older translation; when updating the same folder, accept replacing the existing files.
4. Enable the mod, select English / English (US) in the game or emulated system language settings, and launch the game. Text will appear in Brazilian Portuguese.

Expected structure:

    <game mod folder>/
      FEFW_PTBR/
        romfs/
          Msg/
            USen/
              *.msbt.zst

Avoid nested `romfs/romfs` or `FEFW_PTBR/FEFW_PTBR/romfs` folders. This ZIP is not an NSP update. TXT files are instructions only.

## Method 2 — Replace files in an already extracted RomFS

1. Close the game and back up the original `romfs/Msg/USen` folder.
2. Extract the translation and merge its `romfs` directory with the destination RomFS, or copy the 522 files in `romfs/Msg/USen/` directly into the extracted RomFS `Msg/USen/` directory.
3. When prompted, choose **Replace the files in the destination**. Do not delete unrelated game files.
4. Use the modified RomFS in your compatible environment and select English. Do not try to copy folders directly into a closed NSP/XCI file.

## Replace another language instead

To retain English, inspect the exact target language folder name under `Msg` in your own RomFS. Rename `USen` in your copy of the translation to that exact folder name (including case). Install using either method and select the corresponding game or emulated system language.

This replaces an existing language, rather than adding a menu option. The patch was prepared for USen; other locales must have compatible resources and game versions. Keep a backup and test first. Do not rename `Msg` or the `.msbt.zst` files.

## Troubleshooting

Restart the game and check the mod toggle, folder depth, and selected language. Disable conflicting translation mods. FPS patches are not included; performance mods may coexist if they do not replace the same resources. To uninstall, remove/disable the mod (method 1) or restore your backup (method 2). Other game versions, locales and environments have not been fully certified.
