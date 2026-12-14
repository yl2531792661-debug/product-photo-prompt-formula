"""Product Photo Prompt Formula entry for make.fun.

A fill-in template where every photographic decision is a locked slot,
plus one filled example. Kept under 120 words and the 780-character gate.
"""

import os

ENTRY = (
    "FORMULA: Studio photo of [PRODUCT: material+colour+shape], "
    "[ANGLE: 3/4 front, eye-level], centred, fills 70% frame, on "
    "[SURFACE], seamless [BACKGROUND] backdrop, [PROP: one blurred "
    "scale cue], [KEY: large softbox upper-left]+[FILL: white reflector "
    "right]+rim light, [LENS: 85mm f/8], tack-sharp label, true colour, "
    "soft shadow, [MOOD: clean premium]; no hands/clutter/watermark/"
    "distorted logo. Rule: change only bracketed slots, keep light/lens fixed.\n"
    "EXAMPLE: Studio photo of matte sage ceramic mug, cream interior, "
    "3/4 front eye-level, centred fills 70%, on pale oak, seamless "
    "warm-ivory backdrop, blurred linen napkin, softbox upper-left+"
    "reflector right+rim, 85mm f/8, sharp glaze, true colour, soft "
    "shadow, clean premium; no hands/clutter/watermark."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 780, "entry must fit the 780-character gate"
    assert len(ENTRY.split()) < 120, "entry must stay under 120 words"
    print(f"entry written ({len(ENTRY)} chars, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
