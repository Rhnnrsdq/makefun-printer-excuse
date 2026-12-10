import sys

LINE = "Don't take it personally, it can smell the word FINAL in a filename from across the floor and it is just not ready for that kind of commitment."


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
