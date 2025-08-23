from stats import word_counter , char_apperance, char_count
import sys
def get_book_text(file_path):
    with open (file_path) as f:
        file_contents = f.read()
    return file_contents



def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    path= sys.argv[1]
    file_contents=get_book_text(path)
    words_in_book=word_counter(file_contents)
    char_apperances= char_apperance(file_contents)
    sorted_chars= char_count(char_apperances)
    
    print("============ BOOKBOT ============")
    print(f'Analyzing book found at {path}')
    print("----------- Word Count ----------")
    print(f'Found {words_in_book} total words')
    print("--------- Character Count -------")
    for char in sorted_chars:
        print(f'{char["char"]}: {char["nums"]}')

    

main()