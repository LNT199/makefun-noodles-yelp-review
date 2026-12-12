import os


def build_entry():
    rating = "★" + "☆" * 4
    verdict = "★" * 5
    parts = [
        rating + " ",
        "I'm the third packet this week, ",
        "boiled at 2:07 a.m. ",
        "in yesterday's mug ",
        "over an essay due at nine — ",
        "then Minh shuffles in ",
        "with a second bowl: ",
        '"Same time tomorrow, yeah?" ',
        verdict,
    ]
    return "".join(parts)


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return target
    return os.path.join(target, "entry.txt")


def main():
    entry = build_entry()
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
