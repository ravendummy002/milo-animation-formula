#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked formula to /output/entry.txt.

One program, one text, no network, no extra files. The formula is a prompt
template + workflow for AI animation video of "Milo the Orange Cat and the
Rain Lantern": one character lock and one sound lock, pasted verbatim into
every scene, plus concrete tool chain and settings a stranger can follow.
"""

import os

FORMULA = """MILO FORMULA: Milo the Orange Cat and the Rain Lantern
CHAR LOCK (verbatim every scene): Milo, orange tabby, amber eyes, white chest, pink nose, big head, short legs; cel-shaded 3D, orange fur, curious face.
SOUND LOCK: rain (drizzle -18dB) + lantern hum (220Hz -24dB) every scene; piano, 72bpm; whisper in finale only.
S1 STREET: [LOCK] Milo alone on wet cobbles at dusk, rain past a lamp; wide push-in, blue-grey.
S2 ALLEY: [LOCK] Milo follows a flicker down an alley, puddles reflect amber; low track, rain softens.
S3 LANTERN: [LOCK] Milo finds a glowing paper lantern; close-up, gold light on his face, hum swells.
S4 FINALE: [LOCK] Milo curls by the lantern, rain easing, dawn rising; whisper: 'home is a light that waits.'
WORKFLOW: 1) Freeze both locks. 2) Runway Gen-4/Kling 2.1, 16:9, 24fps, 5s, seed 42, neg 'extra limbs, morphing face, text'. 3) Topaz upscale; grade teal/amber, LUT 'Rainlight'. 4) DaVinci: rain -18, hum -24, piano -12dB. 5) Check: same cat, hum, palette."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
