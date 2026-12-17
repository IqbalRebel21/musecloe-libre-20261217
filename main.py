"""Kitchen Perfumery: an original inspired-by Libre recipe.

Writes one short DIY perfume recipe (gate: 1-800 UTF-8 characters)
to /output/entry.txt. The formula is built for a beginner at a
kitchen table: one small 30.0 g spray bottle, every ingredient
weighed in grams, and every amount a multiple of 0.1 g so a basic
0.1 g kitchen scale can measure it. Lavender leads in both the top
and the heart, as in Libre's public notes, over an orange-blossom
and jasmine heart and a soft musk-vanilla base. It is an original
inspired-by interpretation, not the proprietary formula.
"""

import os

ENTRY = """Libre at the Kitchen Table (one 30.0g bottle)
An original inspired-by blend, not the proprietary formula. Use fragrance oils/accords; weigh in grams on a 0.1g scale.
Top: lavender 0.6g, mandarin 0.5g, blackcurrant 0.3g, petitgrain 0.3g.
Heart: lavender 0.6g, orange blossom 0.7g, jasmine 0.5g.
Base: musk 0.6g, vanilla 0.5g, cedar 0.3g, ambergris accord 0.1g.
Perfumer's alcohol 25.0g. Total 30.0g.
1. Stand a clean small spray bottle on the scale, tare it, and weigh in the base, heart, then top oils; swirl.
2. Weigh in the alcohol, cap, and shake 30 seconds.
3. Macerate in a cool, dark place 14 days, shaking once daily for the first week, then spray.
Patch test: dab a little inside your elbow, wait 24 hours, and do not use it if skin reddens or itches."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
