from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()
client = genai.Client()

TALIMAT = """Sen bir müşteri yorumu analiz asistanısın.
Verilen yorumu OLUMLU, OLUMSUZ veya NÖTR olarak sınıflandır.
Cevabı tam olarak şu formatta ver:
Duygu: <OLUMLU/OLUMSUZ/NÖTR>
Sebep: <tek cümle>"""


def yorumu_analiz_et(yorum):
    sonuc = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=f"{TALIMAT}\n\nYorum: {yorum}",
    )
    return sonuc.text


if __name__ == "__main__":
    print("Yorum analizcisi (çıkmak için q yaz)")
    while True:
        yorum = input("\nYorum: ").strip()
        if yorum.lower() == "q":
            break
        if yorum:
            try:
                print(yorumu_analiz_et(yorum))
            except errors.APIError as hata:
                print(f"Gemini'ye ulaşılamadı (hata kodu: {hata.code}). Biraz sonra tekrar dene.")