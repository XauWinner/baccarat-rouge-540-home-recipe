"""Write the Baccarat Rouge 540 inspired-by home recipe entry.

Gate: /output/entry.txt must be UTF-8 text of 1-1000 characters,
not only whitespace. The guard below enforces that sealed gate.
"""

import os

ENTRY = (
    "Original inspired-by blend, not the commercial formula. Buy neat, not carrier-oil; 0.01g scale.\n"
    "Blend 5.00g: Iso E Super (amberwood) 2.15, Hedione (jasmine lift) 1.20, Virginia cedarwood 0.50, ambroxan (ambergris) 0.35, fir balsam abs. 0.25, ethyl maltol (sugar cane) 0.20, jasmine sambac abs. 0.15, low-atranol oakmoss 10% in DPG 0.15, Safraleine (saffron) 0.05.\n"
    "Capped glass: 20.00g 96% perfumer's alcohol in warm-not-hot water off stove, ventilated; never flame. Dissolve ambroxan+ethyl maltol; cool. Warm fir till it flows; add fir/cedar/oakmoss, Iso E/Hedione/jasmine, Safraleine last; shake. Iso E/Hedione: sheer amberwood volume. Total 25.00g=20% parfum; oakmoss active 0.06% finished.\n"
    "Label; macerate capped/dark 4 weeks, shake daily week 1; blotter weeks 2,4: settled as alcohol bite fades to amber-sugar. Warm+shake if crystals return.\n"
    "Patch-test inner forearm 48h; if calm, spray bottle: 2 sprays neck/chest. Avoid broken skin/eyes; store capped/dark/cool. Too strong? 4g+1g alcohol=16%."
)


def validate(text):
    """Reject anything outside the sealed 1-1000 character gate."""
    if not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if len(text) > 1000:
        raise ValueError(f"entry is {len(text)} characters, over the 1000 cap")
    text.encode("utf-8")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
