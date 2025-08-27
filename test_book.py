# tests/test_book.py
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from book import Book

def test_book_str():
    book = Book("1984", "George Orwell", "1234567890")
    assert str(book) == "1984 by George Orwell (ISBN: 1234567890)"

def test_book_to_dict():
    book = Book("Sapiens", "Yuval Noah Harari", "111222333")
    assert book.to_dict() == {
        "title": "Sapiens",
        "author": "Yuval Noah Harari",
        "isbn": "111222333"
    }

def test_book_from_dict():
    data = {
        "title": "Clean Code",
        "author": "Robert C. Martin",
        "isbn": "9780132350884"
    }
    book = Book.from_dict(data)
    assert book.title == "Clean Code"
    assert book.author == "Robert C. Martin"
    assert book.isbn == "9780132350884"
