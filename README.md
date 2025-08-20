# 📚 Kütüphane Yönetim Sistemi

Modern ve kullanıcı dostu bir kütüphane yönetim uygulaması. Bu proje, kitapları yönetmek için hem komut satırı hem de web arayüzü sunar.

## 🌟 Özellikler

### Temel Fonksiyonlar
- ✅ **ISBN ile Otomatik Kitap Ekleme**: Open Library API kullanarak
- ✅ **Manuel Kitap Ekleme**: Başlık, yazar ve ISBN ile
- ✅ **Kitap Silme**: ISBN numarasına göre
- ✅ **Kitap Arama**: ISBN ile hızlı arama
- ✅ **Kitap Listeleme**: Tüm koleksiyonu görüntüleme
- ✅ **Veri Kalıcılığı**: JSON dosyasında otomatik kaydetme

### Arayüzler
- 🖥️ **Komut Satırı Arayüzü**: Terminal üzerinden tam kontrol
- 🌐 **Web Arayüzü**: Modern ve responsive tasarım
- 📡 **REST API**: Üçüncü parti uygulamalar için

## 🏗️ Proje Yapısı

```
LibraryProject/
├── 📄 main.py              # Komut satırı uygulaması
├── 🌐 api.py               # FastAPI web servisi
├── 📚 library.py           # Kütüphane yönetim sınıfı
├── 📖 book.py              # Kitap model sınıfı
├── 🎨 index.html           # Web arayüzü
├── 💾 library.json         # Veri dosyası
├── 📋 requirements.txt     # Python bağımlılıkları
├── 🐳 Dockerfile           # Docker konfigürasyonu
├── 🧪 tests/               # Test dosyaları
│   ├── test_api.py
│   ├── test_book.py
│   └── test_library.py

```

## � Kurulum

### Gereksinimler
- Python 3.10 veya üstü
- İnternet bağlantısı (Open Library API için)

### Adım 1: Depoyu İndirin
```bash
git clone <repository-url>
cd LibraryProject
```

### Adım 2: Sanal Ortam Oluşturun (Önerilen)
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac
```

### Adım 3: Bağımlılıkları Yükleyin
```bash
pip install -r requirements.txt
```

## � Kullanım

### 1. Komut Satırı Uygulaması
```bash
python main.py
```

**Menü Seçenekleri:**
1. ISBN ile Kitap Ekle (Open Library)
2. Manuel Kitap Ekle
3. Kitap Sil
4. Kitapları Listele
5. Kitap Ara (ISBN)
6. Çıkış

### 2. Web Uygulaması
```bash
python api.py
```

**Erişim Adresleri:**
- 🏠 Ana Sayfa: http://127.0.0.1:8000
- 📚 API Dokümantasyonu: http://127.0.0.1:8000/docs
- 🔧 API Endpoint'leri: http://127.0.0.1:8000/api

### 3. Docker ile Çalıştırma
```bash
# Docker imajı oluştur
docker build -t library-app .

# Konteyner çalıştır
docker run -p 8000:8000 -v "$(pwd)/library.json:/app/library.json" --name library library-app
```

## �️ API Endpoints

### Kitap İşlemleri

| Method | Endpoint | Açıklama |
|--------|----------|----------|
| `GET` | `/api/books` | Tüm kitapları listele |
| `POST` | `/api/books` | ISBN ile kitap ekle |
| `POST` | `/api/books/manual` | Manuel kitap ekle |
| `GET` | `/api/books/{isbn}` | Belirli kitabı getir |
| `DELETE` | `/api/books/{isbn}` | Kitap sil |

### Örnek Kullanım

#### ISBN ile Kitap Ekleme
```bash
curl -X POST "http://127.0.0.1:8000/api/books" \
     -H "Content-Type: application/json" \
     -d '{"isbn": "9780743273565"}'
```

#### Manuel Kitap Ekleme
```bash
curl -X POST "http://127.0.0.1:8000/api/books/manual" \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Suç ve Ceza",
       "author": "Dostoyevski",
       "isbn": "9789750719387"
     }'
```

## 🧪 Test Etme

Tüm testleri çalıştırmak için:
```bash
python -m pytest tests/ -v
```

Belirli bir test dosyasını çalıştırmak için:
```bash
python -m pytest tests/test_library.py -v
```

## � Veri Yapısı

Kitaplar `library.json` dosyasında şu formatta saklanır:

```json
[
    {
        "title": "Kitap Başlığı",
        "author": "Yazar Adı",
        "isbn": "9781234567890"
    }
]
```

## 🔧 Teknik Detaylar

### Kullanılan Teknolojiler
- **Backend**: Python, FastAPI, httpx
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Veri**: JSON dosya sistemi
- **API**: OpenLibrary.org REST API
- **Test**: pytest
- **Konteynerizasyon**: Docker

### Önemli Özellikler
- **Asenkron HTTP İstekleri**: httpx kullanarak performanslı API çağrıları
- **CORS Desteği**: Frontend-backend entegrasyonu için
- **Hata Yönetimi**: Kapsamlı exception handling
- **Veri Doğrulama**: Pydantic modelleri ile
- **Responsive Tasarım**: Mobil uyumlu web arayüzü

## � Bilinen Sınırlamalar

- Kitap verileri yalnızca yerel JSON dosyasında saklanır (veritabanı yok)
- Open Library API'nin erişilebilirliğine bağımlılık
- Eş zamanlı kullanıcı desteği sınırlı

**⭐ Bu projeyi beğendiyseniz, yıldız vermeyi unutmayın!**
