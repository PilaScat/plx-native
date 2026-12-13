# Watch Party mockups for PlxNative

Twenty 1920×1080 boards for the Watch Party UX agreed in
[#1090](https://github.com/plxnative/plx-native/discussions/1090). Each board is one screen state, in the
order a person meets them.

The room indicator of point 3 has its own seven boards in [room-indicator/](room-indicator/README.md).

Under each board is a frame of the PlxNative simulator, rendered from `b8930bbb7` against the demo library
(`tools/scenes.patch` adds the five `wp-*` scenes). The Watch Party parts are HTML drawn over that frame. Every
colour and type size comes from `tokens.css`, and positions follow the simulator frames. `tools/gen_tokens.py`
reads `tokens.css` out of `ui/src/theme.rs`,
`gfx/src/gfx/tokens.rs`, `ui/src/consts.rs`, `ui/src/decision_alert.rs`, `media/src/player/text_style.rs` and
`screens/src/search/layout.rs`. `tokens-sources.md` gives the file and line of each value.

| # | Board | Ground |
| --- | --- | --- |
| 1 | [Door: account menu, with the Watch Party row](png/01-door-account-menu.png) | Home |
| 2 | [Door: player `…` menu in a room, the count on the row](png/02-door-player-menu-in-room.png) | player |
| 3 | [Door: player `…` menu outside a room](png/03-door-player-menu-no-room.png) | player |
| 4 | [Room panel over the live player: waiting for people](png/04-panel-waiting.png) | player |
| 5 | [Room panel: an active room with host controls and Make host](png/05-panel-active-host.png) | player |
| 6 | [Watch Party page: outside a room](png/06-page-outside-room.png) | page |
| 7 | [Watch Party page: in a room as host, Watch with the room after a failed open, Make host](png/07-page-in-room-host.png) | page |
| 8 | [Watch Party page: a copy of a different length](png/08-page-mismatch.png) | page |
| 9 | [Choose a copy: no copy found](png/09-page-choose-a-copy.png) | page |
| 10 | [Join room: the TV keyboard up and "no such room"](png/10-page-join-room-error.png) | page |
| 11 | [HUD with subtitles: "Anna paused"](png/11-hud-event-paused.png) | player |
| 12 | [HUD with subtitles: "Only the host can control playback"](png/12-hud-host-only.png) | player |
| 13 | [HUD with subtitles: "Waiting for Anna…" beside the busy mark](png/13-hud-waiting.png) | player |
| 14 | [The one-time privacy notice](png/14-prompt-privacy.png) | page |
| 15 | [The host presses Back in the player](png/15-prompt-host-leaves.png) | player |
| 16 | [A guest after Back: the way back](png/16-page-guest-way-back.png) | page |
| 17 | [Duration mismatch](png/17-prompt-duration-mismatch.png) | player |
| 18 | [End of room](png/18-prompt-room-ended.png) | player |
| 19 | [Back from the background: "Ben is now the host"](png/19-hud-back-new-host.png) | player |
| 20 | [Back from the background: the room is gone, with Rejoin](png/20-prompt-room-gone-rejoin.png) | player |

The TV keyboard on board 10 is webOS's own and the simulator does not draw it: the band stands in for it at
`KEYBOARD_H`. The subtitles on boards 11-13 are drawn in the caption style of `text_style.rs`, because the demo
film has no text track.

To redraw: apply `tools/scenes.patch`, capture the scenes with `tools/screenshots.py --keep` into `grounds/`,
run `tools/gen_tokens.py`, `tools/make_haze.py`, `tools/make_boards.py` and `tools/make_credits.py`, then
render each `boards/*.html` with a Chromium at `--window-size=1920,1080 --force-device-scale-factor=1
--screenshot`.

Credits and licences are in [CREDITS.md](CREDITS.md).
