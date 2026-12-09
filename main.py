"""Entry for make.fun: The Funniest Thing Your Phone Would Say."""
import os

# The entry line: 144 characters, limit 200.
# Written by this program to $MAKEFUN_OUTPUT_DIR/entry.txt, no trailing newline.
LINE = (
    "I have 2% battery, 47 unread messages and a cracked screen, "
    "yet I'm the one reminding you to drink water. "
    "So tell me: who is the smart one here?"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
