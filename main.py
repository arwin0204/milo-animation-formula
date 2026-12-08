#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula for "Milo the Orange Cat and the Rain
Lantern" to /output/entry.txt. Deterministic, stdlib only: the entry is
a fixed string constant, no time, randomness, network or file reads.
"""

import os

ENTRY = (
    "MILO LOCK (repeat verbatim in every scene): orange tabby kitten, "
    "round face, big amber eyes, pink nose, white chest patch, short tail "
    "with dark tip, soft cel-shaded fur, head-to-body 1:1.2, tiny red scarf. "
    "SOUND LOCK: same rain loop + low lantern hum under every scene; soft "
    "piano, no dialogue. S1 RAINY STREET: Milo alone on wet cobblestones, "
    "cold blue rain, wide shot. S2 ALLEY SEARCH: Milo peers under crates "
    "as a lantern flickers ahead. S3 LANTERN FOUND: Milo touches the "
    "glowing paper lantern; warm amber floods the frame. S4 LANTERN GLOW: "
    "Milo carries it home, rain eases, amber light wins. WORKFLOW: "
    "0) Character sheet: one Milo reference still reused as image prompt "
    "in every shot; 1) Midjourney stills, seed 42 locked, --ar 16:9; "
    "2) Runway Gen-4 image-to-video, 24fps, motion 5; 3) Topaz upscale "
    "4K; 4) Premiere: cut on rain beats, grade teal shadows/amber "
    "highlights, -14 LUFS. CAMERA: slow dolly-in, eye-level; lantern "
    "warm vs rain blue, coherent first frame to last."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be 1-1000 UTF-8 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 1000 and ENTRY.strip(), "entry out of gate"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
