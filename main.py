#!/usr/bin/env python3
"""milo-01: Scene-Locked Milo Animation Formula.

Writes the final formula text to /output/entry.txt (or to the path given
as the first argument, for local testing). The text is 998 characters:
a copy-paste prompt template, verbatim character and sound locks, and a
five-scene application to Milo the Orange Cat and the Rain Lantern.
Python 3 standard library only; no network, no input files.
"""

import os
import sys

ENTRY = (
    "MILO FORMULA \u2014 Milo the Orange Cat and the Rain Lantern: one cat, one rain, one hum.\n"
    "CAT LOCK (paste verbatim every scene): Milo, small orange tabby, round face, big amber eyes, "
    "white chest, pink nose, short tail, red collar, brass bell.\n"
    "SOUND LOCK: rain drizzle -18dB all scenes; lantern hum 60Hz sine -24dB, grows as lantern nears; "
    "piano 72BPM A minor, swells at S4; warm narrator -12dB, a line per scene.\n"
    "TEMPLATE: CAT + SCENE + ACTION + CAMERA + LIGHT + SOUND. Seed 7701, 16:9, 24fps, 5s/shot.\n"
    "S1 Rainy street: Milo walks wet cobblestones, neon reflections, wide 35mm, cool 6500K.\n"
    "S2 Alley puddle: Milo stops, lantern glow ripples, low angle.\n"
    "S3 Lantern shop: Milo nudges door, warm 3200K spills out, close-up.\n"
    "S4 Lantern lights: Milo lifts paw, lantern ignites, amber halo, push-in.\n"
    "S5 Glow: Milo sits under lantern, rain eases, dawn, pull-back.\n"
    "WORKFLOW: 1 Flux stills. 2 Kling img2vid, last frame=next first. 3 DaVinci teal-orange grade. "
    "4 Mix to -14LUFS. 5 QC: same cat, same hum, no drift."
)

MAX_CHARS = 1000


def main(argv):
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    text = ENTRY
    if not text.strip():
        print("error: entry is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print("error: entry is %d chars, over the 1000 limit" % len(text), file=sys.stderr)
        return 1
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm what landed on disk is exactly the entry.
    with open(out, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        print("error: written output does not match the entry", file=sys.stderr)
        return 1
    print("wrote %d chars to %s" % (len(text), out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
