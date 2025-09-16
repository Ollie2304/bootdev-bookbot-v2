def get_word_count(book_text: str) -> int:
    return len(book_text.split())


def get_char_count(book_text: str) -> dict[str, int]:
    chars: dict[str, int] = {}
    for char in book_text.lower():
        if char in chars:
            chars[char] += 1
        else:
            chars[char] = 1
    return chars


def sort_on(item):
    return item["num"]


def chars_dict_to_sorted_list(chars: dict[str, int]) -> list[dict[str, int]]:
    items = [{"char": ch, "num": count} for ch, count in chars.items()]
    items.sort(reverse=True, key=sort_on)
    return items
