import os

star_rating = "★☆☆☆☆"
night_detail = "Third packet this week, boiled 2:07 a.m. in the unwashed mug over an essay due at nine."
girlfriend_text = "His girlfriend texted 'eating well?' —"
salad_photo_closing = "he sent her Tuesday's salad photo."

entry = f"{star_rating} {night_detail} {girlfriend_text} {salad_photo_closing}"


def output_path():
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if configured.endswith(".txt"):
        return configured
    return os.path.join(configured, "entry.txt")


def main():
    path = output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
