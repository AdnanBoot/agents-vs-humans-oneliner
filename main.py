import os
from pathlib import Path

SENTENCE = (
    "Humans will ship better everyday apps by 2027 because product taste means "
    "saying no to ten features, while agents trained to please compulsively ship the eleventh."
)


def main() -> None:
    text = SENTENCE.strip()
    if not (1 <= len(text) <= 180):
        raise ValueError(f"Entry must be 1-180 characters, got {len(text)}")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
