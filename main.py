import os
from pathlib import Path

REVIEW = (
    "Being human: a subscription I never bought, rent due monthly, "
    "knees on backorder, sleep the only charger included: ★★☆☆☆."
)


def output_dir() -> Path:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(chosen)


def main() -> None:
    assert 1 <= len(REVIEW) <= 180
    assert len(REVIEW.split()) <= 25
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
