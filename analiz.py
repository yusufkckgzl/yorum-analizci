from dotenv import load_dotenv
from google import genai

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
            print(yorumu_analiz_et(yorum))