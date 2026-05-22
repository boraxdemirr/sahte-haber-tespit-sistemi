# Sahte Haber Tespit Sistemi

## Proje Amacı

Bu projede haber metinlerinin gerçek mi yoksa sahte mi olduğunu tahmin eden bir sistem geliştirildi.

Kullanıcı sisteme bir haber metni girerek yapay zekanın yaptığı tahmini görebilmektedir.

---

## Kullanılan Teknolojiler

- Python
- Streamlit
- Pandas
- Scikit-learn
- NLTK

---

## Kullanılan Yöntemler

Projede doğal dil işleme teknikleri kullanılmıştır.

Metinler önce temizlenmiş daha sonra TF-IDF yöntemi ile sayısal verilere dönüştürülmüştür.

Makine öğrenmesi modeli olarak Logistic Regression kullanılmıştır.

---

## Veri Seti

Projede Kaggle üzerinden alınan sahte ve gerçek haber veri setleri kullanılmıştır.

- Fake.csv
- True.csv

---

## Sistemin Özellikleri

- Haber metni girme
- txt dosyası yükleme
- Metin temizleme işlemleri
- Sahte / gerçek haber tahmini
- Basit kullanıcı arayüzü

---

## Model Başarısı

Model yaklaşık %98 doğruluk oranı ile çalışmaktadır.

---

## Çalıştırma Komutu

Terminale aşağıdaki komut yazılarak proje çalıştırılabilir.

```bash
python -m streamlit run uygulama.py