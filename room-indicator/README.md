# Room indicator mockups for Płyń

Seven 1920×1080 boards for point 3 of
[#1090](https://github.com/plyn-tv/plyn/discussions/1090#discussioncomment-20360901): a button next to the
profile avatar while you are in a room, and Watch Party left in the account menu outside one.

Under boards 1-6 is a frame of the Płyń simulator, rendered from `f923c31f8` (#1730) against the demo
library; boards 2-5 are taken in a room of three. The room button is HTML drawn over that frame. Colours,
type sizes and the bar's geometry come from `tokens.css`, which `tools/gen_tokens.py` reads out of
`ui/src/theme.rs`, `ui/src/widgets.rs`, `gfx/src/gfx/tokens.rs` and four more files; `tokens-sources.md`
gives the file and line of each value. The button's glass is CSS standing in for the bar's material.

| # | Board | Ground |
| --- | --- | --- |
| 1 | [Outside a room: the bar as today](png/01-outside-room.png) | Home |
| 2 | [In a room: the room button beside the chip, with the count](png/02-room-at-rest.png) | Home |
| 3 | [Focus on the room button: it unfurls "3 in room"](png/03-room-button-focus.png) | Home |
| 4 | [Focus on the chip: the button moves along with the unfurled name](png/04-room-chip-focus.png) | Home |
| 5 | [The account menu in a room: it covers the button, its row carries the count](png/05-room-menu.png) | Home |
| 6 | [Search in a room](png/06-room-search.png) | Search |
| 7 | [The mark: four glyphs, and the count from 1 to 12](png/07-mark.png) | none |

Board 3's ground is board 4's frame with the chip band of board 2's: `tools/make_grounds.py` checks that the
two frames differ only in the chip and the Play button.

To redraw: run `tools/gen_tokens.py <checkout> .`, `tools/make_grounds.py .` and `tools/make_room_boards.py .`,
then render each `boards/*.html` with a Chromium at `--window-size=1920,1080 --force-device-scale-factor=1
--screenshot`.

Credits and licences are in [CREDITS.md](CREDITS.md).

## The built button

`sim/` holds frames of the simulator built from `36c7d08da`, the head of the PR that builds the button,
against the demo library in a room of three: [the bar at rest, with focus on the button and with focus on the
chip](sim/bar-states.png) (enlarged twice), [Home at rest](sim/02-room-at-rest.png),
[Search with focus on the button](sim/06b-room-search-button-focus.png) and
[the Watch Party page its OK opens](sim/08-room-press.png).

[`sim/reconnect-states.png`](sim/reconnect-states.png) is from `da5bb1584`, in a room of two on Home (enlarged
twice): connected; the relay paused, so the room reconnects, at the top of the fade and at its floor; and back
once the relay resumes.
