from stats import word_count, char_count, sort_characters
import sys

def get_book_text(path_to_file):
    with open(path_to_file, 'r') as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    text = get_book_text(f"./{sys.argv[1]}")
    num_words = word_count(text)
    print(f"Found {num_words} total words")

    counts = char_count(text)
    #print(counts)

    sorted_chars = sort_characters(counts)

    for item in sorted_chars:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")

main()