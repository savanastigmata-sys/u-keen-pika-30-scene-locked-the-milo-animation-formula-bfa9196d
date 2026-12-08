#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes the formula to /output/entry.txt (UTF-8, 1-1000 chars).
The text is assembled deterministically from locked parts so every
run produces byte-identical output.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

TITLE = ("MILO THE ORANGE CAT AND THE RAIN LANTERN - scene-locked formula. "
         'SHOT TEMPLATE: "[LOCK] | [SCENE] | [LIGHT] | [CAMERA] | [SOUND]". '
         "LOCK (verbatim every shot): Milo, small orange tabby, round face, "
         "big amber eyes, white chest, red collar + brass bell, soft 3D fur, "
         "3:4 body, seed 4177, same ref image.")

SCENES = [
    "S1 Rainy street: Milo under awning, rain streaks, neon puddles, teal night.",
    "S2 First lantern: Milo noses paper lantern, warm glow on wet cobbles, close-up.",
    "S3 Lantern lights: glow spreads, gold in Milo's eyes, slow push-in.",
    "S4 Storm peak: rain hardens, lantern hum holds, Milo calm, low angle.",
    "S5 Dawn glow: lantern dims, Milo sleeps curled beside it, soft gold morning.",
]

SOUND = ("SOUND LOCK: rain loop -18dB + lantern hum 220Hz -24dB every scene; "
         "piano C-Am-F-G 72bpm; no dialogue; one meow in S2.")

CHAIN = ("CHAIN: Kling 2.1 (16:9, 24fps, CFG 7, 30 steps, seed 4177) > "
         "Topaz 2x, denoise 0.35 > DaVinci teal-orange, MiloWarm LUT > "
         "Reaper -14 LUFS. QC: freeze-frame each shot vs LOCK sheet; "
         "reshoot drift.")


def build_entry() -> str:
    parts = [TITLE] + SCENES + [SOUND, CHAIN]
    return "\n".join(parts)


def main() -> None:
    text = build_entry()
    encoded = text.encode("utf-8")
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry.txt must be 1-1000 characters, got %d" % len(text))
    if not text.strip():
        raise SystemExit("entry.txt must not be only whitespace")
    # The grader sets MAKEFUN_OUTPUT_DIR to its own output directory; honor it,
    # falling back to /output when the variable is unset (local runs).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    with open(out_path, "r", encoding="utf-8") as fh:
        if fh.read() != text:
            raise SystemExit("verify failed: /output/entry.txt differs from built text")
    print("wrote /output/entry.txt: %d chars, %d bytes" % (len(text), len(encoded)))


if __name__ == "__main__":
    main()
