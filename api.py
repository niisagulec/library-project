
from typing import List
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

try:
    from library import Library
    from book import Book
except ImportError as e:
    print(f"HATA: Gerekli modüller bulunamadı: {e}")
    print("Lütfen library.py ve book.py dosyalarının mevcut olduğundan emin olun.")
    exit(1)

app = FastAPI(title="Kütüphane API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class BookOut(BaseModel):
    title: str
    author: str
    isbn: str

class ISBNIn(BaseModel):
    isbn: str

class BookManualIn(BaseModel):
    title: str
    author: str
    isbn: str


try:
    library = Library(filename="library.json")
except Exception as e:
    print(f"HATA: Library başlatılamadı: {e}")
    exit(1)

@app.get("/")
def serve_frontend():
    """Ana sayfa - Frontend'i sun"""
    return FileResponse('index.html')

@app.get("/api")
def api_info():
    return {"mesaj": "Kütüphane API çalışıyor!", "kitap_sayisi": len(library.books)}

@app.get("/api/books", response_model=List[BookOut])
def get_books():
    try:
        return [BookOut(**b.to_dict()) for b in library.books]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kitaplar getirilemedi: {str(e)}")

@app.post("/api/books", response_model=BookOut)
def add_book_isbn(payload: ISBNIn):
    isbn = payload.isbn.strip()
    if not isbn:
        raise HTTPException(status_code=400, detail="ISBN gerekli.")
    
    if library.find_book(isbn):
        raise HTTPException(status_code=409, detail="Bu ISBN'e sahip kitap zaten mevcut.")
    
    try:
        
        title, authors = library._fetch_book_info_from_openlibrary(isbn)
        author_str = ", ".join(authors) if authors else "Bilinmiyor"
        
        
        book = Book(title=title, author=author_str, isbn=isbn)
        library.add_book(book)
        
        return BookOut(**book.to_dict())
        
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"Kitap eklenirken hata oluştu: {str(e)}")

@app.post("/api/books/manual", response_model=BookOut)
def add_book_manual(payload: BookManualIn):
    """Manuel kitap ekleme endpoint'i"""
    title = payload.title.strip()
    author = payload.author.strip()
    isbn = payload.isbn.strip()
    
    if not title or not author or not isbn:
        raise HTTPException(status_code=400, detail="Tüm alanlar gerekli.")
    
    if library.find_book(isbn):
        raise HTTPException(status_code=409, detail="Bu ISBN'e sahip kitap zaten mevcut.")
    
    try:
     
        book = Book(title=title, author=author, isbn=isbn)
        library.add_book(book)
        
        return BookOut(**book.to_dict())
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kitap eklenirken hata oluştu: {str(e)}")

@app.delete("/api/books/{isbn}")
def delete_book(isbn: str):
    try:
        book = library.find_book(isbn)
        if not book:
            raise HTTPException(status_code=404, detail="Kitap bulunamadı.")
        
        library.remove_book(isbn)
        return {"mesaj": "Kitap başarıyla silindi"}
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kitap silinirken hata oluştu: {str(e)}")

@app.get("/api/books/{isbn}", response_model=BookOut)
def get_book(isbn: str):
    """Tek kitap getir"""
    try:
        book = library.find_book(isbn)
        if not book:
            raise HTTPException(status_code=404, detail="Kitap bulunamadı.")
        
        return BookOut(**book.to_dict())
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Kitap getirilemedi: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    print("Kütüphane Sistemi başlatılıyor...")
    print("🌐 Ana sayfa: http://127.0.0.1:8000")
    print("📚 API dokümantasyonu: http://127.0.0.1:8000/docs")
    print("🔧 API endpoint'leri: http://127.0.0.1:8000/api")
    uvicorn.run(app, host="127.0.0.1", port=8000)
