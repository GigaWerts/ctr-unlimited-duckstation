# CTR Unlimited — dedicated DuckStation instance

Helper files to run the **CTR Unlimited** mod in its own isolated
[DuckStation](https://github.com/stenzek/duckstation) profile, leaving the
normal emulator setup untouched.

The mod requires expanded console memory, CPU overclocking, maximum CD-ROM
speedups and certain enhancements to boot and behave correctly. This project
keeps those settings in a separate DuckStation data directory and launches the
patched game directly from a desktop shortcut.

## Required DuckStation settings

| Setting | Value |
|---|---|
| Console RAM | 8 MB (not forced) |
| CPU clock speed | 1000% (fraction 10/1) |
| CD-ROM read speedup | Maximum |
| CD-ROM seek speedup | Maximum |
| Preload image to RAM | Enabled |
| PGXP geometry correction | Enabled |

`apply-settings.py` writes exactly these values into a DuckStation
`settings.ini` file.

## Layout

```text
~/Games/CTR Unlimited/
├── duckstation/        isolated DuckStation data root (settings, saves, memcards)
├── game/               patched game image
└── game-path           plain-text path to the game image loaded by the launcher
```

The desktop shortcut runs `~/.local/bin/ctr-unlimited`, which starts DuckStation
with `-dataroot "~/Games/CTR Unlimited/duckstation"` and boots the image listed
in `game-path`.

## Usage

```bash
# Re-apply the required settings to another instance's settings.ini
python3 apply-settings.py "$HOME/Games/CTR Unlimited/duckstation/settings.ini"

# Launch the instance (extra DuckStation arguments are forwarded)
~/.local/bin/ctr-unlimited
```

Environment overrides: `CTR_UNLIMITED_ROOT`, `CTR_UNLIMITED_DATAROOT`,
`CTR_UNLIMITED_GAME` and `DUCKSTATION_BIN`.

## What is not in this repository

Game data, mod patches, system firmware and save files are not included.
Users must supply their own legally obtained original disc image, mod patch and
console firmware, plus DuckStation and the `xdelta3` patching tool.

## Créditos

- CTR Unlimited mod by Anfrost / Custom Team Racing
  (<https://customteamracing.com/ctr-unlimited/>).
- Original game: *Crash Team Racing* (1999), developed by Naughty Dog and
  published by Sony Computer Entertainment.
- DuckStation emulator by Stenzek (<https://github.com/stenzek/duckstation>).
- xdelta3 delta compressor by Joshua P. MacDonald
  (<https://github.com/jmacd/xdelta>).
- Marcas, personagens e demais propriedades intelectuais citadas pertencem aos
  respectivos titulares; este projeto não possui vínculo nem endosso deles.

## Aviso de uso

Projeto de **uso pessoal, sem fins comerciais**. Não é destinado a venda,
revenda ou distribuição comercial.

## Uso de IA

Parte deste projeto foi criada, revisada ou documentada com auxílio de
ferramentas de IA, incluindo o **OpenCode**.
