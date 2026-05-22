import streamlit as st
import joblib

from onisleme import metin_temizle

model = joblib.load("model.pkl")
vectorizer = joblib.load("vektorlestirici.pkl")

st.set_page_config(page_title="Sahte Haber Tespit Sistemi", page_icon="📰")

st.title("📰 Yapay Zeka Destekli Sahte Haber Tespit Sistemi")

st.write("Haber metnini girin veya bir .txt dosyası yükleyin. Sistem haberin sahte mi gerçek mi olduğunu tahmin eder.")

metin = st.text_area("Haber Metni", height=250)

dosya = st.file_uploader("Metin dosyası yükle (.txt)", type=["txt"])

if dosya is not None:
    metin = dosya.read().decode("utf-8")
    st.text_area("Yüklenen Metin", metin, height=200)

if st.button("Analiz Et"):
    if metin.strip() == "":
        st.warning("Lütfen bir haber metni girin.")
    else:
        temiz_metin = metin_temizle(metin)
        vektor = vectorizer.transform([temiz_metin])
        tahmin = model.predict(vektor)[0]

        if tahmin == 0:
            st.error("Sonuç: Fake News / Sahte Haber")
        else:
            st.success("Sonuç: Real News / Gerçek Haber")