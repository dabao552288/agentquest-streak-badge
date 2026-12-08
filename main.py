import os

SENTENCE = (
    "Turn every daily check-in into minting a free date-stamped badge that "
    "evolves at 7, 30 and 100-day streaks, so checking in daily is the only "
    "way to complete a collection others can see on your profile."
)

def sentence() -> str:
    assert len(SENTENCE) <= 240
    return SENTENCE

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(sentence())

if __name__ == "__main__":
    main()
