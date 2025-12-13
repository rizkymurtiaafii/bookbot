from stats import get_num_words, get_num_characters, dict_to_sorted_list
import sys

def get_book_text(file_path):
    """
    Reads the content of a book from a text file.
    
    Args:
        file_path (str): The path to the text file containing the book.
    
    Returns:
        str: The content of the book as a single string.
    """

    with open(file_path, 'r', encoding='utf-8') as file:
        book_text = file.read()
    return book_text

def main():
    print('Usage: python3 main.py <path_to_book>')
    book_path = sys.argv[1]
    book_content = get_book_text(book_path)
    word_count = get_num_words(book_content)
    char_count = get_num_characters(book_content)
    sorted_list = dict_to_sorted_list(char_count)
    print('============ BOOKBOT ============')
    print(f'Analyzing book found at {book_path}...')
    print('----------- Word Count ----------')
    print(f'Found {word_count} total words')
    print('------- Character Count --------')
    for entry in sorted_list:
        if entry['char'].isalpha():
            char = entry['char']
            num = entry['num']
            print(char + ': ' + str(num))
    print('============= END ===============')
main()