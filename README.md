# galactic-unicorn-easter

A Happy Easter scene in MicroPython for the Pimoroni Galactic Unicorn (53 x 11 LEDs).

![The scene on 53 by 11 glowing LEDs: a bunny hiding painted eggs, chicks hatching from them and a scrolling HAPPY EASTER!](docs/preview.gif)

The picture is drawn from the script's own frames, not filmed from a board. More at
[ernster.dev/galactic-unicorn-easter](https://ernster.dev/galactic-unicorn-easter/).

> **Commercial licences available.** galactic-unicorn-easter is free and open source under the GPL-3.0. If those terms do not suit what you are building, such as a closed-source product, a commercial licence can be bought from me separately. It covers my own code; Pimoroni's firmware and MicroPython keep their own licences. See [commercial licensing](https://ernster.dev/commercial-licensing.html).

## What it shows

One cycle takes just under half a minute, then starts again:

- **The bunny.** Flowers grow in a meadow under the sun while a white bunny hops across,
  leaving a painted egg wherever it lands.
- **The chicks.** The five eggs wobble, crack and hatch one after another. The chicks
  bounce in their shells as two butterflies flutter over.
- **The message.** HAPPY EASTER! scrolls across in pastel colours through falling blossom.

## Who it is for

Anyone with a Galactic Unicorn and a windowsill that wants some spring on it. It is a
decoration and nothing more: no calendar, no sound and no Wi-Fi.

## Getting it running

Short version: Pimoroni's Galactic Unicorn firmware on the board; [Thonny](https://thonny.org/)
with its interpreter set to **MicroPython (Raspberry Pi Pico)**; open `main.py`; press Run.
Save it to the board as `main.py` to have it start on power-up.

The full setup (firmware, Thonny, choosing the interpreter, the PC preview) is in
[DEVELOPMENT.md](DEVELOPMENT.md).

The LUX + and LUX - buttons on the back set the brightness.

## Changing it

Everything tunable is a named setting near the top of `main.py`:

- **Speed:** `FRAME_MS` and the `*_FRAMES` settings (higher is slower).
- **Eggs:** `EGG_RGBS` holds each egg's shell colour and the colour of its painted band.
- **Flowers and butterflies:** `FLOWER_RGBS` and `BUTTERFLY_RGBS` hold their colours.
- **Pictures:** the bunny, eggs, chicks and flowers are text pictures, one character per
  LED; `.` is transparent and most letters' colours are in `COLOURS`.
- **Message:** `MESSAGE` may only use characters that have a picture in `FONT`
  (H A P Y E S T R ! and space). Add a 7-row picture to `FONT` for any other.

## Documents

- [DEVELOPMENT.md](DEVELOPMENT.md): setting up, running, installing and previewing.
- [ARCHITECTURE.md](ARCHITECTURE.md): how the script is put together.
- [DECISIONS-TRADEOFFS.md](DECISIONS-TRADEOFFS.md): the choices behind it.
- [TESTING.md](TESTING.md): how it is checked.

## Other scenes for the same board

- **Birthday:** a cake with candles to blow out and presents full of balloons.
  [Repo](https://github.com/oernster/galactic-unicorn-birthday) |
  [site](https://ernster.dev/galactic-unicorn-birthday/)
- **Christmas:** Santa dancing between twinkling trees while a sleigh flies over.
  [Repo](https://github.com/oernster/galactic-unicorn-xmas) |
  [site](https://ernster.dev/galactic-unicorn-xmas/)
- **Halloween:** a witch, hovering ghosts and laughing jack-o'-lanterns.
  [Repo](https://github.com/oernster/galactic-unicorn-halloween) |
  [site](https://ernster.dev/galactic-unicorn-halloween/)
- **New Year:** a countdown, a popping champagne cork and fireworks.
  [Repo](https://github.com/oernster/galactic-unicorn-new-year) |
  [site](https://ernster.dev/galactic-unicorn-new-year/)
- **Valentine's Day:** Cupid, a beating heart and two lovebirds.
  [Repo](https://github.com/oernster/galactic-unicorn-valentine) |
  [site](https://ernster.dev/galactic-unicorn-valentine/)

## Supporting the project

This scene is free and stays free: no paid tier, no licence key and no feature held back
behind a donation. If it brightened your windowsill, a donation supports my work on this
and [my other projects](https://ernster.dev).

<a href="https://www.paypal.com/ncp/payment/M7XJUDDW6MMA8"><img src="docs/donate.png" alt="Donate through PayPal" width="120"></a>

## Licence

GPL-3.0; see [LICENSE](LICENSE). Commercial licences are described at
[ernster.dev/commercial-licensing.html](https://ernster.dev/commercial-licensing.html).
