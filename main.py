"""Write one mouth-watering sentence (max 180 characters) describing the single best real-world upgrade to turn a packet of instant noodles into a restaurant-grade bowl, to /output/entry.txt.

One upgrade only: a jammy yolk and chilli oil, with the sensory payoff last."""

import os

LINE = "Crack a soft-boiled egg with a jammy yolk into the broth, swirl in chilli oil, and the cheap noodles turn silky, golden, restaurant-grade."

MAX_CHARS = 180


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert LINE == LINE.strip()
    assert "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
