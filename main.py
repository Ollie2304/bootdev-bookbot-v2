import sys
from stats import get_word_count
from stats import get_char_count
from stats import chars_dict_to_sorted_list


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    path = sys.argv[1]
    try:
        text = get_book_text(path)
    except FileNotFoundError:
        print(f"Error: Could not find file at {path}")
        sys.exit(1)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {get_word_count(text)} total words")
    print("--------- Character Count -------")

    chars = get_char_count(text)
    sorted_chars = chars_dict_to_sorted_list(chars)
    for item in sorted_chars:
        ch = item["char"]
        if ch.isalpha():
            print(f"{ch}: {item['num']}")

    print("============= END ===============")


def get_book_text(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


main()
