
from book import Book
from library import Library

def main():
    library = Library()

    while True:
        print("\n--- KÜTÜPHANE MENÜSÜ ---")
        print("1. ISBN ile Kitap Ekle (Open Library)")
        print("2. Manuel Kitap Ekle")
        print("3. Kitap Sil")
        print("4. Kitapları Listele")
        print("5. Kitap Ara (ISBN)")
        print("6. Çıkış")

        choice = input("Seçiminizi girin (1-6): ").strip()

        if choice == "1":
            isbn = input("ISBN: ").strip()
            if not isbn:
                print("ISBN boş olamaz.")
                continue
            library.add_book_by_isbn(isbn)

        elif choice == "2":
            title = input("Kitap Başlığı: ").strip()
            author = input("Yazar: ").strip()
            isbn = input("ISBN: ").strip()
            if not (title and author and isbn):
                print("Başlık, yazar ve ISBN boş olamaz.")
                continue
            book = Book(title, author, isbn)
            library.add_book(book)

        elif choice == "3":
            isbn = input("Silinecek kitabın ISBN numarası: ").strip()
            library.remove_book(isbn)

        elif choice == "4":
            library.list_books()

        elif choice == "5":
            isbn = input("Aranacak kitabın ISBN numarası: ").strip()
            book = library.find_book(isbn)
            if book:
                print("Kitap bulundu:")
                print(book)
            else:
                print("Kitap bulunamadı.")

        elif choice == "6":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Geçersiz seçim. Lütfen 1-6 arasında bir değer girin.")

if __name__ == "__main__":
    main()
