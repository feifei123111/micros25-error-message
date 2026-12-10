MESSAGE = "Error 503: Motivation temporarily unavailable \u2014 it left for the weekend on Friday at 4:59 PM. Please retry Monday, or insert coffee to continue."


def main():
    import pathlib

    out = pathlib.Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(MESSAGE, encoding="utf-8")


if __name__ == "__main__":
    main()
