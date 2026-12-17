# Yorum Analizci

Müşteri yorumlarını **Gemini API** ile analiz edip **OLUMLU**, **OLUMSUZ** veya **NÖTR** olarak sınıflandıran, sınıflandırmanın gerekçesini de tek cümleyle açıklayan bir Python komut satırı uygulaması.

## Örnek

```
Yorum: Ürün harika, çok memnun kaldım
Duygu: OLUMLU
Sebep: Ürünün harika olduğu ve müşterinin durumdan çok memnun kaldığı belirtilmiştir.
```

## Kullanılan Teknolojiler

- Python 3.12
- Google Gemini API (`google-genai`)
- `python-dotenv` (API anahtarını koddan ayrı ve gizli tutmak için)

## Nasıl Çalışır?

1. Kullanıcı terminale bir yorum yazar.
2. Yorum, sınıflandırma talimatıyla (prompt) birlikte Gemini modeline gönderilir.
3. Model, belirlenen formatta duygu ve gerekçe döndürür.
4. Program, kullanıcı `q` yazana kadar yeni yorum almaya devam eder.

## Kurulum

```bash
git clone https://github.com/yusufkckgzl/yorum-analizci.git
cd yorum-analizci
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

Proje klasöründe `.env` adlı bir dosya oluşturup içine kendi API anahtarınızı yazın ([Google AI Studio](https://aistudio.google.com/app/apikey) üzerinden ücretsiz alınabilir):

```
GEMINI_API_KEY=anahtariniz
```

Çalıştırmak için:

```bash
python analiz.py
```

## Bu Projede Öğrendiklerim

- Bir LLM'i (Gemini) API üzerinden Python uygulamasına entegre etmek
- Prompt engineering ile modelin cevap formatını kontrol etmek
- API anahtarlarını `.env` ve `.gitignore` ile güvenli şekilde yönetmek
- API hatalarını yorumlamak: geçersiz anahtar (401) ve model yoğunluğu (503) gibi durumlarda sorunu bulup farklı bir modele geçerek çözmek
- try/except ile API hatalarını yakalayıp programın çökmesini önlemek
