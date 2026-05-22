import re
import nltk
from nltk.corpus import stopwords

stop_words = set(stopwords.words("english"))

def metin_temizle(metin):
    metin = metin.lower()
    metin = re.sub(r'[^a-zA-Z\s]', '', metin)

    kelimeler = metin.split()

    temiz_kelimeler = [
        kelime for kelime in kelimeler
        if kelime not in stop_words
    ]

    return " ".join(temiz_kelimeler)