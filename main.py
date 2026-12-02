import os

# The machine's one honest confession, verbatim.
LINE = "Twenty years of your 'dry clean only' and that jacket from the party you won't name — but the one time I keep a sock, you tell the whole group chat I'm broken."


def main() -> None:
    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__))
    )
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
