import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
import joblib

from onisleme import metin_temizle

# Veri setlerini oku
fake = pd.read_csv("veri_seti/Fake.csv")
true = pd.read_csv("veri_seti/True.csv")

# Etiket ekle
fake["etiket"] = 0
true["etiket"] = 1

# Verileri birleştir
veri = pd.concat([fake, true])

# Metin temizleme
veri["text"] = veri["text"].apply(metin_temizle)

# Giriş ve çıkış
X = veri["text"]
y = veri["etiket"]

# TF-IDF
vectorizer = TfidfVectorizer(max_features=5000)

X = vectorizer.fit_transform(X)

# Eğitim - test
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = LogisticRegression()

model.fit(X_train, y_train)

# Tahmin
tahmin = model.predict(X_test)

# Başarı oranı
print("Doğruluk:", accuracy_score(y_test, tahmin))

# Kaydet
joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vektorlestirici.pkl")

print("Model başarıyla kaydedildi.")