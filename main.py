import os

ENTRY = (
    "FORMULA: Studio product photo of [PRODUCT: material + color + hero detail], "
    "[ANGLE: eye-level three-quarter view], centered on [BACKGROUND: seamless "
    "warm-white backdrop, soft contact shadow], lit by [LIGHTING: large softbox "
    "45° left, white fill card right], shot on [LENS: 85mm, f/8, tack-sharp "
    "label, zero distortion], [STYLE: clean e-commerce hero, true color, "
    "no props, generous negative space].\n"
    "EXAMPLE: Studio product photo of a matte sage ceramic pour-over dripper "
    "with ribbed walls, eye-level three-quarter view, centered on seamless "
    "warm-white backdrop, soft contact shadow, lit by large softbox 45° left, "
    "white fill card right, shot on 85mm, f/8, tack-sharp glaze, zero "
    "distortion, clean e-commerce hero, true color, no props, generous "
    "negative space."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
