import sys
import os
from unittest.mock import patch

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from book import Book
from library import Library


def setup_function(function):
   
    test_file = "test_library.json"
    if os.path.exists(test_file):
        os.remove(test_file)


def teardown_function(function):
   
    test_file = "test_library.json"
    if os.path.exists(test_file):
        os.remove(test_file)


def test_add_and_find_book():
    lib = Library(filename="test_library.json")
    book = Book("Test Book", "Tester", "0000")
    lib.add_book(book)
    assert lib.find_book("0000") is not None


def test_remove_book():
    lib = Library(filename="test_library.json")
    book = Book("Delete Me", "Nobody", "1111")
    lib.add_book(book)
    lib.remove_book("1111")
    assert lib.find_book("1111") is None


def test_list_books(capsys):
    lib = Library(filename="test_library.json")
    book = Book("Listed", "Someone", "2222")
    lib.add_book(book)
    lib.list_books()
    captured = capsys.readouterr()
    assert "Listed by Someone (ISBN: 2222)" in captured.out


def test_add_book_by_isbn_success():
    lib = Library(filename="test_library.json")

    
    with patch.object(Library, "_fetch_book_info_from_openlibrary", return_value=("Mock Title", ["Mock Author"])):
        lib.add_book_by_isbn("9999")

    book = lib.find_book("9999")
    assert book is not None
    assert book.title == "Mock Title"
    assert book.author == "Mock Author"


def test_add_book_by_isbn_invalid_isbn(capsys):
    lib = Library(filename="test_library.json")

  
    with patch.object(Library, "_fetch_book_info_from_openlibrary", side_effect=ValueError("Kitap bulunamadı (geçersiz ISBN).")):
        lib.add_book_by_isbn("1234")

    captured = capsys.readouterr()
    assert "Kitap bulunamadı" in captured.out
