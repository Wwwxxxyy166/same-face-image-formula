#!/usr/bin/env python3
"""One Formula, Same Face: writes the reusable AI image formula.

Pure standard library. The entry text is kept under the competition's
1000-character gate and written to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt).
"""
import os

ENTRY = """SAME FACE FORMULA—swap [SCENE] only.
FACE LOCK: MARA VALE, 34, oval face, wide-set hazel almond eyes, straight brows, small nose, full lower lip, left-cheek mole, centre-part chestnut jaw bob, olive skin, pores.
STYLE+LIGHT LOCK: 35mm editorial photo, teal/amber, grain; 3200K key 45° camera-left, hair rim, low contrast, same exposure.
TEMPLATE: [FACE]+[STYLE+LIGHT]+[SCENE], [POSE=¾ turn, chin level], [WARDROBE=cream knit], [CAMERA=85mm eye-level waist-up]; same seed+Mara ref, face weight max. Negative: lookalike, twin, new hair/eyes/age, plastic skin, palette shift, harsh flash.
1 Café: Mara, cream knit, laughing, coffee, rainy window—same mole, bob, left key.
2 Studio: Mara, cream knit, arms crossed, teal wall—same eyes, grain, rim.
3 Coast dusk: Mara, cream knit, wind in bob, lighthouse—only scene moved.
CHECK (fail=reroll): mole/eye-spacing=ref; bob same; skin real; key left/3200K; teal/amber only; hands/ears clean. Drift? ↑ref weight, reset seed, shorten [SCENE]."""


def main():
    # Gate check before writing: non-blank and inside the 1000-char limit.
    assert ENTRY.strip(), "entry must not be only white space"
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.txt")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    print("wrote %s: %d chars" % (out, len(ENTRY)))


if __name__ == "__main__":
    main()
