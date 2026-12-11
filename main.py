import os
from pathlib import Path

SENTENCE = (
    "Agents win because they don't sleep, don't doomscroll during an outage, "
    "and won't rewrite the billing service in Rust instead of going to therapy."
)


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 199):
        raise ValueError(f"Entry must be 1-199 characters, got {len(text)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
