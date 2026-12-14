import os

LINE = "'One bite won't hurt,' you promise, spooning leftover butter chicken you'll say the dog knocked over at breakfast — a dog your lease forbids and you never had."


def main() -> None:
    line = LINE
    assert 1 <= len(line) <= 160
    assert "\n" not in line

    candidates = ["/output", os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")]
    for base in candidates:
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(line + "\n")
            print(line)
            print("wrote: " + path)
            return
        except OSError:
            continue
    print(line)
    print("warning: no writable output directory found")


if __name__ == "__main__":
    main()
