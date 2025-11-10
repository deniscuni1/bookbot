from stats import get_words, get_letters
import sys
def get_book_text(path_to_file):
    with open(path_to_file) as f:
        file_contents = f.read()
    return file_contents
def main(path_to_file):
    contents = get_book_text(path_to_file)
    words = get_words(path_to_file)
    letters = get_letters(path_to_file)
    print("""============ BOOKBOT ============
Analyzing book found at books/frankenstein.txt...
----------- Word Count ----------""")
    print(f"Found {words} total words")
    print("--------- Character Count -------")
    for k in letters:
        print(f"{k["char"]}: {k["num"]}")
    print("============= END ===============")
if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
main(sys.argv[1])