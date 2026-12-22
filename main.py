from pathlib import Path

LINE = (
    "Sorry I jammed on your boarding pass at 6 a.m.; you ignored my "
    "low-toner warnings for six months, and panic is the only "
    "language you ever listen to."
)


def main():
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
