
import os
import sys
from unittest.mock import patch
from fastapi.testclient import TestClient

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from api import app, library

client = TestClient(app)

def setup_function(function):
    
    test_file = "library.json"
    
    library.books = []
    if os.path.exists(test_file):
        
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("[]")

def test_get_books_initially_empty():
    r = client.get("/books")
    assert r.status_code == 200
    assert r.json() == []

def test_post_books_success():
    
    with patch.object(type(library), "_fetch_book_info_from_openlibrary", return_value=("Mock Title", ["Mock Author"])):
        r = client.post("/books", json={"isbn": "12345"})
        assert r.status_code == 200
        data = r.json()
        assert data["title"] == "Mock Title"
        assert data["author"] == "Mock Author"
        assert data["isbn"] == "12345"

    r2 = client.get("/books")
    assert len(r2.json()) == 1

def test_post_books_already_exists():
    with patch.object(type(library), "_fetch_book_info_from_openlibrary", return_value=("Mock", ["A"])):
        client.post("/books", json={"isbn": "999"})
    r = client.post("/books", json={"isbn": "999"})
    assert r.status_code == 409

def test_post_books_not_found():
    with patch.object(type(library), "_fetch_book_info_from_openlibrary", side_effect=ValueError("Kitap bulunamadı (geçersiz ISBN).")):
        r = client.post("/books", json={"isbn": "000"})
        assert r.status_code == 404

def test_delete_books():
    with patch.object(type(library), "_fetch_book_info_from_openlibrary", return_value=("T", ["A"])):
        client.post("/books", json={"isbn": "42"})
    r = client.delete("/books/42")
    assert r.status_code == 200

    r2 = client.delete("/books/42")
    assert r2.status_code == 404
