# Architecture

One MicroPython script, `main.py`, with a few PC tools beside it that run the same script.

## Rules it keeps

- **`main.py` stands alone.** It imports only MicroPython's own modules and Pimoroni's
  `galactic` and `picographics`, so installing it is copying one file.
- **Settings at the top.** Speeds, colours, pictures and text are named settings above the
  code.
- **Every pen is made once, at the start.** No frame creates one.
- **Nothing is drawn off the display.** Every single pixel goes through `dot()`, which
  skips anything outside 53 x 11, so the bunny and the message can come and go at the
  edges. The preview's stand-in display fails on a pixel that is off it.
- **The tools never copy the script.** The preview and the pictures come from running
  `main.py` itself.

## One cycle

`main()` repeats three acts, each a loop that draws one frame at a time:

| Act | What it draws |
| --- | --- |
| `hide_eggs()` | The meadow growing, the bunny hopping across and the eggs it leaves. |
| `hatch()` | The meadow, the eggs hatching in turn, the chicks and the butterflies. |
| `message()` | Falling blossom, the grass and the scrolling text. |

Each frame is drawn back to front, so later things cover earlier ones. `show()` then reads
the brightness buttons, puts the frame on the LEDs and sleeps for whatever is left of
`FRAME_MS`.

## The parts

- `draw_meadow()`: the sun, the cloud, the flowers and the grass. The first act hands its
  frame count to the second, so the cloud drifts on without a jump.
- `bunny_at()`: where the bunny is on any frame. A hop covers `HOP_LENGTH`, which is also
  the space between eggs, so it always lands on an egg's place.
- `draw_egg()`: one egg, whole, wobbling, cracked or hatched, by how long ago its turn came.
- `pens_with()`: the usual colours plus a few of an object's own, which lets one picture
  serve every egg, flower and butterfly.
- `build_text()`: turns the message into lit pixels from `FONT`, once, at the start.

## The PC tools

`preview/runner.py` puts `preview/stubs/` ahead of everything else on the import path,
replaces MicroPython's clock with one that never moves and runs `main.py` until it has the
number of frames asked for. `preview.py` prints those frames; `render.py` draws them as LEDs.

See also [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md), [DEVELOPMENT.md](DEVELOPMENT.md)
and [TESTING.md](TESTING.md).
