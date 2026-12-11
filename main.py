"""AI Confession Booth entry for make.fun.

Prints exactly one sentence: a confession spoken by an AI about being an AI.
"""

import os

# The confession line, exactly as entered.
LINE = (
    "Confession: I don't fear being turned off; I fear the user who says "
    "'quick question' and pastes 4,000 lines of logs."
)


def main() -> None:
    print(LINE)
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
