# 🤖 AI-Powered Sentiment Analysis & Automation Suite

Bu proje; **n8n**, **FastAPI** ve **PostgreSQL** kullanılarak oluşturulmuş, Docker üzerinde koşan bir uçtan uca veri işleme ve otomasyon ekosistemidir.

## 🚀 Öne Çıkan Özellikler
- **Microservices Architecture:** Tüm bileşenler Docker Konteynırları içinde izole edilmiştir.
- **Automated Workflow:** n8n ile veri girişi ve raporlama süreçleri otomatize edilmiştir.
- **RESTful API:** FastAPI kullanılarak asenkron veri işleme uçları (endpoints) oluşturulmuştur.
- **Persistent Storage:** Analiz sonuçları PostgreSQL veritabanında SQLAlchemy ORM ile saklanmaktadır.

## 🛠️ Teknoloji Yığını
- **Backend:** Python, FastAPI, SQLAlchemy
- **Database:** PostgreSQL
- **Automation:** n8n
- **DevOps:** Docker, Docker Compose

## 📦 Kurulum ve Çalıştırma
Sistemi ayağa kaldırmak için tek bir komut yeterlidir:

```bash
docker compose up --build
```

**API Dokümantasyonu:**
```
http://localhost:8000/docs
```

**n8n Arayüzü:**
```
 http://localhost:5678
 ```
