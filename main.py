from stats import word_counter

def get_book_text(file_path):
    with open (file_path) as f:
        file_contents = f.read()
    return file_contents


def main():
    file_contents=get_book_text("books/frankenstein.txt")
    words_in_book=word_counter(file_contents)
    print(f'{words_in_book} words found in the document')

main()