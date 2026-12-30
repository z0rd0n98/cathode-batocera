# Cathode for Batocera

> This fork has been ported to Batocera. See [BATOCERA.md](BATOCERA.md) for all install options, theme settings and maintenance notes. The original ES-DE layouts are in the git history and upstream at https://github.com/hplant6/cathode-es-de.

## Credits

Cathode was designed and built by [Henry Plant (hplant6)](https://github.com/hplant6), and all of its artwork, videos and layouts are his work. The original theme is [Cathode for ES-DE](https://github.com/hplant6/cathode-es-de). This repository is an unofficial fork that only adapts it to run on Batocera. It is not affiliated with or endorsed by the original author or the ES-DE project, and support requests for the Batocera port should go to this fork, not upstream.

## Install on Batocera

You need Batocera v39 or newer and about 1 GB free on the `share` partition. The port is on the `batocera-port` branch.

1. Get the theme onto your computer:

   ```bash
   git clone -b batocera-port https://github.com/z0rd0n98/cathode-batocera.git cathode-es-de
   ```

2. Copy the folder to `/userdata/themes/` on the Batocera machine, so that `theme.xml` is at `/userdata/themes/cathode-es-de/theme.xml`. Either copy it into `themes` on the `share` network folder, or use rsync:

   ```bash
   rsync -av --exclude .git cathode-es-de/ root@batocera.local:/userdata/themes/cathode-es-de/
   ```

3. Restart EmulationStation, then choose `cathode-es-de` in Start > User interface settings > Theme set.

To update, pull the latest changes, copy the whole folder again and restart EmulationStation.

## Test the install

With the media option set to Videos (Start > User interface settings > Theme configuration), open a game list and check:

1. A game with a video: the cover art shows briefly, then the video plays with the CRT overlay on top.
2. A game without a video: only the cover art shows, with no CRT overlay.
3. The game count shows a number, and the rating stars, detail icons and divider lines are visible.
4. The heart, book and "E" icons appear only for favorites, games with a manual and kids' games.
5. Everything still looks right after scrolling quickly through the list.

If something looks wrong, check `/userdata/system/logs/es_log.txt` for theme errors.

# Original README: Cathode for ES-DE
Cathode is an ES-DE theme designed with love as a tribute to the golden days of CRT gaming. Originally crafted for large TV displays, it has since evolved to support a wide variety of gaming handhelds. While standard aspect ratios are supported, new ones will be considered if enough requests are made. Cathode is always open to new features and suggestions, so feel free to add your own. 

Feel free to explore the different color schemes and variations - happy gaming!

## Variants

Carousels - 3D Box Art
> Gameslist carousel uses 3d Box art to display games

Carousels - Cover Image
> Gameslist carousel uses cover images to display games

Carousel/System, Grid/Games
> Carousel for systems and grid for gameslist

Carousel/System, List/Games
> Carousel for systems and list for gameslist

Grids
> Grids are used for both sytems and gameslist

Grid/System, Carousel Box/Games
> Grid for systems and carousel with 3d box art for gameslist

Grid/System, Carousel Cover/Games
> Grid for systems and carousel with cover images for gameslist

Grid/System, List/Games
> Grid for systems and lists for gameslist

Lists
> lists are used for both sytems and gameslist

List/System, Carousel Box/Games
> List for systems and carousel with 3d box art for gameslist

List/System, Carousel Cover/Games
> List for systems and carousel with cover images for gameslist

List/System, Grid/Games 
>List for systems and grid for gameslist

Low-end Devices

## Color schemes

Classic(Red)
> Default Classic(Red) theme with all of the goodies enabled

Classic(Red)[Images]
> Default red theme with background video animations and game screenshots used for game previews

Classic(Red)[No Videos]
> Default red theme with no videos used for background animations or game previews

Classic(Red)[No Clock]
> Trial scheme for removing the clock graphics. It is based off of the Classic(Red) theme with videos enabled.  

Classic(Blue)
> Classic(Blue) theme with all of the goodies enabled

Classic(Blue)[Images]
> Blue theme with background video animations and game screenshots used for game previews

Classic(Blue)[No Videos]
> Blue theme with no videos used for background animations or game previews

Classic(Yellow)
> Classic(Yellow) theme with all of the goodies enabled

Classic(Yellow)[Images]
> Yellow theme with background video animations and game screenshots used for game previews

Classic(Yellow)[No Videos]
> Yellow theme with no videos used for background animations or game previews

Cyber Neon
> Cyber Neon theme with all of the goodies enabled

Cyber Neon [Images]
> Cyber Neon theme with background video animations and game screenshots used for game previews

Cyber Neon [No Videos]
> Cyber Neon theme with no videos used for background animations or game previews

Cyber Teal
> Cyber Teal theme with all of the goodies enabled

Cyber Teal [Images]
> Cyber Teal theme with background video animations and game screenshots used for game previews

Cyber Teal [No Videos]
> Cyber Teal theme with no videos used for background animations or game previews

Resident Eerie
> Resident Eerie theme with all of the goodies enabled

Resident Eerie [Images]
> Resident Eerie theme with background video animations and game screenshots used for game previews

Resident Eerie [No Videos]
> Resident Eerie theme with no videos used for background animations or game previews

Nautical
> Nautical theme with all of the goodies enabled

Nautical [Images]
> Nautical theme with background video animations and game screenshots used for game previews

Nautical [No Videos]
> Nautical theme with no videos used for background animations or game previews

Grape
> Grape theme with all of the goodies enabled

Grape [Images]
> Grape theme with background video animations and game screenshots used for game previews

Grape [No Videos]
> Grape theme with no videos used for background animations or game previews

Gameboy
> Gameboy theme with all of the goodies enabled

Gameboy [Images]
> Gameboy theme with background video animations and game screenshots used for game previews

Gameboy [No Videos]
> Gameboy theme with no videos used for background animations or game previews

Xbox Live
> Xbox Live theme with all of the goodies enabled

Xbox Live [Images]
> Xbox Live theme with background video animations and game screenshots used for game previews

Xbox Live [No Videos]
> Xbox Live theme with no videos used for background animations or game previews

Virtualboy
> Virtualboy theme with all of the goodies enabled

Virtualboy [Images]
> Virtualboy theme with background video animations and game screenshots used for game previews

Virtualboy [No Videos]
> Virtualboy theme with no videos used for background animations or game previews

Orange Phosphor
> Orange Phosphor theme with all of the goodies enabled

Orange Phosphor [Images]
> Orange Phosphor theme with background video animations and game screenshots used for game previews

Orange Phosphor [No Videos]
> Orange Phosphor theme with no videos used for background animations or game previews

Low-end devices
> A color scheme that is intended for low power android devices with a small screen. Assets have been sized to reduce video memory.

## Font sizes

Medium

Large

Small

Extra large

## Supported Aspect ratios

16:9

16:10

3:2

4:3

21:9

1:1

## Transitions

Default

Instant

Slide

Fade
