# Decisions and trade-offs

The deliberate choices this scene rests on: what was chosen, what it costs and why.

**One file.** The whole program is a single script, so installing it is one save in
Thonny. The cost is a longer file, with the pictures and the font sitting beside the code.

**A little story, in order.** The bunny hides the eggs, the eggs hatch, then the message
goes by. Somebody glancing over sees only one part of it at a time.

**A night sky behind a sunny meadow.** The sky is left dark, so the colours stand out and
fewer LEDs are lit. A blue sky would look more like day.

**Only the letters the message needs.** The font holds no others, which keeps the file
short. A different message may need a letter drawn first.

**Pictures as text.** The bunny, eggs, chicks and flowers are drawn in characters, one for
each LED, so they can be changed in any editor. They are slower to draw than a stored image.

**Drawn pictures, not a film.** The pictures in the README and on the site come from the
script's own frames, so they can be redrawn after any change. They show the layout and the
movement faithfully; the glow is an approximation of real LEDs.
