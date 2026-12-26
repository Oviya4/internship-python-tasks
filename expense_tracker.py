import re
from pathlib import Path


def count_words_in_file(file_path: str, top_n: int = 10) -> None:
    path = Path(file_path)

    if not path.exists():
        print(f"Error: '{file_path}' file not found.")
        return

    with path.open("r", encoding="utf-8") as f:
        text = f.read()

    if not text.strip():
        print(f"'{file_path}' is empty. No words to count.")
        return

    words = re.findall(r"[a-zA-Z0-9']+", text.lower())
    word_counts: dict[str, int] = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    sorted_words = sorted(word_counts.items(), key=lambda item: item[1], reverse=True)

    print(f"\nFile: {file_path}")
    print(f"Total words: {len(words)}")
    print(f"Unique words: {len(word_counts)}")
    print(f"\nTop {min(top_n, len(sorted_words))} most common words:")

    for rank, (word, count) in enumerate(sorted_words[:top_n], start=1):
        print(f"  {rank}. {word}: {count}")


def main() -> None:
    file_name = input("Enter .txt file path (default: sample.txt): ").strip()
    if not file_name:
        file_name = "sample.txt"
    count_words_in_file(file_name, top_n=10)


if __name__ == "__main__":
    main()