#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe to /output/entry.txt.
Deterministic: the same text is written on every run.
"""
import sys
from pathlib import Path

RECIPE = """SMOKY CHILLI-CRISP FRIED RICE (serves 2)
Rice: 400g day-old jasmine rice, fridge-cold. Sauce: 1 tbsp light soy, 1 tbsp kecap manis, 1 tsp fish sauce, 1 tsp sesame oil. Protein: 150g chicken thigh, diced. Veg: 80g peas, 2 spring onions. Egg: 2. Aromatics: 3 garlic cloves, 1 tsp ginger, 2 tbsp chilli crisp.
1. Heat 2 tbsp oil in a wok on high until smoking, 1 min. Fry chicken 3 min until browned; remove.
2. Fry garlic, ginger and chilli crisp 30 sec. Add rice, press flat, fry 2 min untouched for char, then toss.
3. Push rice aside; scramble eggs 1 min. Stir in sauce, peas and chicken; toss 2 min on high. Fold in spring onions.
Variations: swap chicken for 150g prawns; or add 1 tbsp kimchi and 1 tsp gochujang.
Tips: cold day-old rice keeps grains separate; a ripping-hot wok gives smoke, not steam; fry in batches so rice never turns soggy."""

OUTPUT = Path("/output/entry.txt")


def verify() -> int:
    """Smoke test: write to a temp dir and check the gate (1-1000 chars, UTF-8)."""
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "entry.txt"
        out.write_text(RECIPE, encoding="utf-8")
        text = out.read_text(encoding="utf-8")
        chars = len(text)
        ok = 1 <= chars <= 1000 and text.strip() != ""
        print(f"verify {'ok' if ok else 'FAIL'}: {chars} chars, "
              f"{len(text.encode('utf-8'))} bytes, UTF-8, within gate 1-1000")
        return 0 if ok else 1


def main(argv):
    if argv and argv[0] == "--verify":
        return verify()
    out = Path(argv[0]) if argv else OUTPUT
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(RECIPE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
