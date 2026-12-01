"""Pitch the 1 kg High-Protein Pizza — entry program.

Writes one short pitch (1-600 chars, UTF-8) to /output/entry.txt.
Protein math: 250 g strong flour (~25 g) + 200 g Greek yogurt (~18 g)
+ 150 g low-fat mozzarella (~33 g) + 40 g parmesan (~14 g)
+ 150 g chicken breast (~46 g) = ~136 g protein per 1 kg pizza,
so the "around 130 g" claim in the pitch is conservative and believable.
Chosen from a 6-candidate panel (see NOTES.md): candidate A won because it
leads with the protein number, names every ingredient with amounts, sells
the eating, stays practical, and ends on a call to bake tonight.
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza, around 130 grams of protein \u2014 and it still tastes "
    "like pizza night. The base is 250 g strong flour kneaded with 200 g Greek "
    "yogurt, so the crust bakes chewy, not chalky. Then 150 g tomato passata, 150 g "
    "low-fat mozzarella, a snowfall of parmesan, and 150 g sliced chicken breast "
    "with torn basil. Twelve minutes in a hot home oven and the cheese blisters, "
    "the edges go golden, the chicken stays juicy. No protein powder, no weird "
    "flour, nothing you can't buy at the corner shop \u2014 just a whole pizza you "
    "can eat and still hit your protein for the day. Bake it tonight."
)


def main() -> None:
    text = PITCH.strip()
    if not 1 <= len(text) <= 600:
        raise ValueError(f"pitch length {len(text)} is outside the 1-600 gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
