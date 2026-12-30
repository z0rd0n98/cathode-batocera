# Cathode for Batocera

This is a port of [Cathode for ES-DE](https://github.com/hplant6/cathode-es-de) by Henry P. to Batocera's
EmulationStation (theme format version 7). It reuses all of the original artwork, videos, fonts and
sounds; only the XML layouts were rewritten, because Batocera's theme engine is not compatible with
ES-DE's (ES-DE's `variant`, `colorScheme`, `aspectRatio` blocks and `gamelist` view don't exist in Batocera).

Tested against: the Batocera EmulationStation theme reference (`THEMES.md`) and source, and on one real
Batocera system. Not every color scheme, aspect ratio and view style has been checked, so please report layout issues.

## Requirements

- Batocera v39 or newer (needs WebP images, `if=` filters and `{system:...}` bindings)
- About 1 GB of free space on the `share` partition (the theme ships ~900 MB of videos)

## Installation

The theme folder must end up at `/userdata/themes/cathode-es-de/` with `theme.xml` directly inside it.

### Option A: over the network (Windows, macOS or Linux)

1. Make sure your Batocera machine is on the network (Main menu > Network settings) and note its IP address.
2. Open the `share` folder:
   - Windows: type `\\BATOCERA\share` (or `\\<ip-address>\share`) in File Explorer.
   - macOS: Finder > Go > Connect to Server > `smb://batocera.local/share`.
   - Linux: `smb://batocera.local/share` in your file manager.
3. Copy this whole repository folder into `share/themes/`, so you have `share/themes/cathode-es-de/theme.xml`.
   You can leave out the `.git` folder.

### Option B: from a Linux PC with rsync

```bash
rsync -av --exclude .git ./ root@batocera.local:/userdata/themes/cathode-es-de/
```

The default root password is `linux`.

### Option C: directly on the Batocera box over SSH

```bash
ssh root@batocera.local
cd /userdata/themes
git clone https://github.com/z0rd0n98/cathode-batocera.git cathode-es-de
```

### Activate it

1. Press Start > User interface settings > Theme set, and choose `cathode-es-de`.
2. Go back out of the menu; EmulationStation reloads the theme. If it doesn't appear, restart EmulationStation
   (Start > Quit > Restart EmulationStation) so the new folder is detected.

## Theme options

Start > User interface settings > Theme configuration:

| Option | Choices |
| --- | --- |
| Color scheme | Classic (Red, Blue, Yellow), Cyber Neon, Cyber Teal, Resident Eerie, Nautical, Grape, Gameboy, Xbox Live, Virtualboy, Orange Phosphor |
| Font size | Medium (default), Large, Small |
| Background and preview media | Videos; Animated system view with still game previews; No videos (for low-power devices) |
| CRT clock frame | On / Off |

Game list style is Batocera's own setting (Start > User interface settings > Game list view style):
`Detailed` or `Basic` gives the Cathode list layout, `Grid` gives the box-art grid layout.

Color schemes can also be set per system (Batocera feature: select a system, open its theme options).

## How the ES-DE features were mapped

| ES-DE | Batocera port |
| --- | --- |
| Colour schemes and their [Images]/[No Videos]/[No Clock] versions | `colorset` subset plus separate `media` and `clockframe` subsets |
| Font size setting | `fontsize` subset |
| Variants (carousel/grid/list for systems and games) | Horizontal logo carousel for systems; list and grid game views via Batocera's view-style setting |
| Aspect ratios 16:9, 16:10, 21:9, 4:3, 3:2, 1:1 | Detected automatically with `if="${screen.ratio} == ..."` |
| Per-system folders for ES-DE names | One folder per Batocera system name, pointing at the matching artwork (for example `megadrive`, `lynx` > `atarilynx`, `gamecube` > `gc`, `3ds` > `n3ds`, arcade boards > `arcade`) |
| Systems not listed | Root `theme.xml` falls back to the default artwork |

Not ported, because Batocera's engine has no equivalent: the 3D-box and cover game carousels and TV-cabinet
overlays, the low-power variant's single-screen layout, ES-DE badges (replaced with favorite, manual and
kid-game icons), the "completed" field and scanline rendering on videos. The ES-DE images were tinted with a
`brightness` boost that Batocera lacks, so dark system logos may render darker than in ES-DE.

## Maintaining the port

`batocera/main.xml` holds all layouts. Color sets, font sizes and the per-system folders are generated:

```bash
python3 batocera/generate.py
```

It reads `batocera/source/es-de-base.xml` (the original ES-DE `base.xml`) for colors and font sizes, and its
`ALIASES` table maps Batocera system names to Cathode artwork names. Add entries there when Batocera adds systems.

While editing, `F5` on a keyboard reloads the theme, and errors go to `/userdata/system/logs/es_log.txt`.

## License

The original Cathode theme is the work of [Henry Plant](https://github.com/hplant6) and is published without a license, so no license is granted for it here. See [LICENSE](LICENSE) for the full notice. All artwork credit goes to the original author.

## Menus

The Start and Select menus use the same dark colours, Akrobat font and switch/slider icons as ES-DE's default dark menu scheme (`batocera/menu/menu.xml`).
