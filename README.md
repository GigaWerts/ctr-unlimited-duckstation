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
| Recompiler ICache | Enabled |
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
├── game/               patched CTR Unlimited game image
├── custom-tracks/      standalone custom track cups sharing the same instance
└── game-path           plain-text path to the CTR Unlimited game image
```

The single desktop shortcut runs `~/.local/bin/ctr-custom-tracks`, which shows
the unified menu (CTR Unlimited plus installed custom track cups) and starts
DuckStation with `-dataroot "~/Games/CTR Unlimited/duckstation"`. All games
share this one isolated DuckStation instance; `~/.local/bin/ctr-unlimited`
starts CTR Unlimited directly.

## Usage

```bash
# Re-apply the required settings to another instance's settings.ini
python3 apply-settings.py "$HOME/Games/CTR Unlimited/duckstation/settings.ini"

# Launch the instance (extra DuckStation arguments are forwarded)
~/.local/bin/ctr-unlimited

# Open the track/cup picker menu (CLI argument does a case-insensitive match)
~/.local/bin/ctr-custom-tracks
~/.local/bin/ctr-custom-tracks "SNES Special Cup"
```

### Custom track cups

Standalone custom track patches target the original game and replace slots in
the ROM, so they cannot be merged into the CTR Unlimited patch. They are
installed as separate game images under `custom-tracks/` and run with the same
isolated DuckStation profile, which already has the required 8 MB RAM,
overclocking, ICache and CD-ROM speedup settings. Each game image gets its own
memory card automatically.

`ctr-custom-tracks` lists CTR Unlimited and every installed cup and launches
the chosen image. Pass `--track-dir <folder>` or set `CTR_UNLIMITED_TRACKS_DIR`
to use another folder.

Not included in this repository: track patches, patched images, saves.

Environment overrides: `CTR_UNLIMITED_ROOT`, `CTR_UNLIMITED_DATAROOT`,
`CTR_UNLIMITED_GAME` and `DUCKSTATION_BIN`.

## What is not in this repository

Game data, mod patches, system firmware and save files are not included.
Users must supply their own legally obtained original disc image, mod patch and
console firmware, plus DuckStation and the `xdelta3` patching tool.


## Native PC build (CTR Unlimited on CTR Expanded)

A native PC build is available separately from the DuckStation setup:
[bigboi49/ctr-unlimited](https://github.com/bigboi49/ctr-unlimited), a fork of
CTR Expanded with improved AI, League mode, Twin Turbo, new race items,
spectator mode and optional racer/track packs. It requires a 32-bit Linux build
toolchain and your own NTSC-U disc image.

The helper script `ctr-unlimited-native` launches an installation placed at
`~/Games/CTR Unlimited Expanded` (override with `CTR_UNLIMITED_NATIVE_ROOT`).

## Créditos

- CTR Unlimited mod by Anfrost / Custom Team Racing
  (<https://customteamracing.com/ctr-unlimited/>).
- Original game: *Crash Team Racing* (1999), developed by Naughty Dog and
  published by Sony Computer Entertainment.
- DuckStation emulator by Stenzek (<https://github.com/stenzek/duckstation>).
- xdelta3 delta compressor by Joshua P. MacDonald
  (<https://github.com/jmacd/xdelta>).
- Custom track community and catalog: CTR Custom Tracks
  (<https://ctrcustomtracks.com/>); each installed track/cup credits its
  respective author on its download page.
- Marcas, personagens e demais propriedades intelectuais citadas pertencem aos
  respectivos titulares; este projeto não possui vínculo nem endosso deles.

## Aviso de uso

Projeto de **uso pessoal, sem fins comerciais**. Não é destinado a venda,
revenda ou distribuição comercial.

## Uso de IA

Parte deste projeto foi criada, revisada ou documentada com auxílio de
ferramentas de IA, incluindo o **OpenCode**.
