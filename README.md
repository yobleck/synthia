# synthia
TUI music player frontend for mocp (broken?), mpd (recommended), mpv (recommended) and xmms2 (broken?) (miniaudio and sdl3 WIP).

replacement for [mocs2](https://github.com/yobleck/mocs)

```
SYNTHIA HELP SCREEN:
args:
    -h, --help:     shows this screen

keybinds:
    q:              quit
    space:          toggle play/pause
    s:              stop
    b/n:            previous/next song
    ,/.:            volume up/down
    enter:          enter folder/add song and all songs after it in folder to queue and play
    left/right:     seek +/-2 seconds
    up/down:        scroll song list
    pgup/pgdn:      scroll song list by 10
    m:              cycle sort mode
    M:              toggle sort reverse mode

backends:
    mocp            mocp is currently broken on my computer
    xmms2           was mostly functional
    mpd             recommended
    miniaudio       WIP
    pygame          WIP
    sdl3            TODO
    mpv             recommended

notes:
    only use full absolute file paths in settings.json and .m3u8 playlist files
    all #EXT info in .m3u8 files is ignored

TODO:
    make keybinds a config file
    home end keys to go to top and bottom of folder
    add songs before cursor to end of playlist or add repeat option
    add more info to status bar like volume, repeat, shuffle
    path to config file cmd arg
    miniaudio, pygame, ffplay, sdl backends```
