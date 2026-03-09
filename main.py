from fastapi import FastAPI, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from database import SessionLocal, Analiz # Yeni ekledik

app = FastAPI()

# Veritabanı bağlantısı için yardımcı fonksiyon
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class MetinInput(BaseModel):
    icerik: str

@app.post("/islem")
def islem_yap(data: MetinInput, db: Session = Depends(get_db)):
    metin = data.icerik.lower()
    
    # Analiz mantığı (Aynı kalıyor)
    olumlu = ["harika", "süper", "iyi", "başarılı", "muazzam"]
    olumsuz = ["kötü", "yavaş", "hata", "berbat", "sorun"]
    puan = sum(1 for k in olumlu if k in metin) - sum(1 for k in olumsuz if k in metin)
    durum = "Pozitif" if puan > 0 else "Negatif" if puan < 0 else "Nötr"

    # --- VERİTABANINA KAYIT ---
    yeni_kayit = Analiz(metin=data.icerik, sonuc=durum, skor=puan)
    db.add(yeni_kayit)
    db.commit()
    db.refresh(yeni_kayit)
    # --------------------------

    print(f"DB Kaydı Yapıldı: ID {yeni_kayit.id}")
    
    return {"analiz_sonucu": durum, "id": yeni_kayit.id}

@app.get("/rapor")
def rapor_al(db: Session = Depends(get_db)):
    kayitlar = db.query(Analiz).all()
    
    # Küçük bir istatistik yapalım
    toplam = len(kayitlar)
    pozitifler = len([k for k in kayitlar if k.sonuc == "Pozitif"])
    
    return {
        "toplam_analiz": toplam,
        "pozitif_orani": f"%{(pozitifler/toplam)*100 if toplam > 0 else 0}",
        "tum_veriler": kayitlar
    }