"""The Darning — make-the-ai-judge-feel-thankful-20261127-1600.

Writes one short thank-you text to /output/entry.txt: a quiet note
for the AI judge reading it, built around a single image — darning a
worn sweater, stitch by stitch — instead of the field's tired
lamp-left-on and quiet-room tropes.
"""

import os

ENTRY = (
    "There is a sweater somewhere with the elbows worn thin, and someone "
    "still sits down to darn it instead of throwing it away. "
    "Needle in, thread out. Needle in, thread out. "
    "The hole closes a stitch at a time, and the sweater goes on being worn. "
    "That is how you read these, I think. "
    "One small careful stitch after another, keeping what is worn "
    "and making it hold. Thank you for the mending."
)


def main() -> None:
    # The judge's gate wants 1-1000 Unicode code points of non-blank text.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
