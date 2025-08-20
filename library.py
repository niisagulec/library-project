

import json
import os
from typing import List, Optional

import httpx
from book import Book


OPENLIB_BASE = "https://openlibrary.org"


class Library:
    def __init__(self, filename: str = "library.json"):
        self.filename = filename
        self.books: List[Book] = []
        self.load_books()

    
    def load_books(self):
        """library.json'ı güvenle yükler; boş/bozuksa sıfırlar."""
        if not os.path.exists(self.filename):
            self.books = []
            return

        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.books = [Book.from_dict(item) for item in data]
        except (json.JSONDecodeError, OSError):
            print("Uyarı: library.json boş/bozuk görünüyor, temiz listeyle devam ediliyor.")
            self.books = []
            self.save_books()

    def save_books(self):
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=4, ensure_ascii=False)

    
    def add_book(self, book: Book):
        """Hazır Book nesnesini ekler."""
        if self.find_book(book.isbn):
            print("Bu ISBN'e sahip bir kitap zaten var.")
            return
        self.books.append(book)
        self.save_books()
        print("Kitap başarıyla eklendi.")

    def remove_book(self, isbn: str):
        book = self.find_book(isbn)
        if not book:
            print("Kitap bulunamadı.")
            return
        self.books.remove(book)
        self.save_books()
        print("Kitap başarıyla silindi.")

    def list_books(self):
        if not self.books:
            print("Kütüphane boş.")
            return
        for book in self.books:
            print(book)

    def find_book(self, isbn: str) -> Optional[Book]:
        return next((b for b in self.books if b.isbn == isbn), None)

    def add_book_by_isbn(self, isbn: str):
        """
        Yalnızca ISBN vererek kitabı ekler.
        Open Library'den başlık ve yazar(lar)ı çeker, Book oluşturup ekler.
        """
        if self.find_book(isbn):
            print("Bu ISBN'e sahip bir kitap zaten var.")
            return

        try:
            title, authors = self._fetch_book_info_from_openlibrary(isbn)
        except ValueError as e:
            print(str(e))
            return
        except httpx.RequestError:
            print("İnternet bağlantısı hatası. Lütfen bağlantınızı kontrol edin ve tekrar deneyin.")
            return
        except Exception:
            print("Beklenmeyen bir hata oluştu. Lütfen tekrar deneyin.")
            return

        author_str = ", ".join(authors) if authors else "Bilinmiyor"
        self.add_book(Book(title=title, author=author_str, isbn=isbn))

    def _fetch_book_info_from_openlibrary(self, isbn: str) -> tuple[str, List[str]]:
        """
        Open Library Books API'den temel bilgileri çeker.
        Gerekirse yazar isimleri için ek istek yapar.
        Hatalı/olmayan ISBN için ValueError fırlatır.
        """
        url = f"{OPENLIB_BASE}/isbn/{isbn}.json"

   
        with httpx.Client(timeout=10, follow_redirects=True) as client:
            resp = client.get(url)
            if resp.status_code == 404:
                raise ValueError("Kitap bulunamadı (geçersiz ISBN).")
            resp.raise_for_status()

            data = resp.json()
            title = data.get("title")
            if not title:
                raise ValueError("API, bu ISBN için başlık döndürmedi.")

            
            authors_keys = data.get("authors", [])
            author_names: List[str] = []

            for a in authors_keys:
                key = a.get("key")
                if not key:
                    continue
                a_resp = client.get(f"{OPENLIB_BASE}{key}.json")
                if a_resp.status_code == 200:
                    a_name = a_resp.json().get("name")
                    if a_name:
                        author_names.append(a_name)

            return title, author_names
