import os

ENTRY = "I'm at 3%, so if you wanted one last scroll, make it a good one — I'm leaving like your ex: mid-sentence."


def main():
    assert ENTRY.strip() and "\n" not in ENTRY and len(ENTRY) + 1 <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
