"""Write the Baccarat Rouge 540 inspired-by home recipe to /output/entry.txt."""

import os
import sys

ENTRY = """Baccarat Rouge 540 inspired-by recipe (not the original formula)
Airy saffron-jasmine over sweet amber woods; makes 25 ml extrait at 20%. Buy pre-diluted materials from Perfumer's Apprentice/Pell Wall; one pipette type, ~20 drops/ml.
Concentrate (drops = %): 100 drops = 5.0 ml = 100%
32 ambroxan 10% in DPG (ambergris/amberwood glow)
8 Iso E Super (amberwood diffusion)
14 cedarwood Atlas oil
12 ethyl maltol 10% in DPG (sugar-cane sweetness)
10 fir balsam absolute 10% in DPG
4 oakmoss absolute 10% in DPG
12 jasmine absolute 10% in DPG
8 saffron tincture 1% in ethanol
Blend in that order, base first, jasmine/saffron last. Cap, rest 24h, add 20 ml perfumer's alcohol: 5 + 20 = 25 ml, 5/25 = 20%. Macerate 4 weeks in a dark 30 ml sprayer, shake daily week 1 then weekly; filter only if cloudy, rest 48h.
Wear 1-2 sprays on pulse points; store upright, cool, dark. Patch-test inner elbow 24h; avoid eyes, broken skin, flames. Oakmoss/jasmine may irritate sensitive skin."""


DROPS = (32, 8, 14, 12, 10, 4, 12, 8)  # concentrate shares, in recipe order


def validate(text):
    if not text.strip():
        raise ValueError("entry is empty")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} chars, over the 1000-char gate")
    if not text.isascii():
        raise ValueError("entry must be ASCII")
    # Arithmetic must add up: 100 drops at ~20 drops/ml = 5.0 ml concentrate,
    # and 5 ml in 5 + 20 = 25 ml total is a 20% extrait.
    if sum(DROPS) != 100:
        raise ValueError(f"concentrate drops sum to {sum(DROPS)}, not 100")
    if sum(DROPS) / 20 != 5.0 or 5 / (5 + 20) != 0.20:
        raise ValueError("dilution math does not hold")
    for drops in DROPS:
        if f"\n{drops} " not in text:
            raise ValueError(f"recipe is missing its {drops}-drop line")
    return text


def main():
    text = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as fh:
        fh.write(text)
    with open("/output/entry.txt", "r", encoding="ascii") as fh:
        written = fh.read()
    if written != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote /output/entry.txt ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
