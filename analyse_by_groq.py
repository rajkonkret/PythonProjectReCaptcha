import os
import base64
import mimetypes
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.environ["GROQ_API_KEY"])

# image_path = Path("produkt.png")
image_path = Path("img_1.png")

mime_type = mimetypes.guess_type(image_path.name)[0] or "image/jpeg"

image_base64 = base64.b64encode(
    image_path.read_bytes()
).decode("utf-8")

response = client.chat.completions.create(
    model="qwen/qwen3.8-27b",
    messages=[
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": """
                          Odczytaj pytanie z obrazka i przeanalizuj wszystkie
                          widoczne obrazki z odpowiedziami.
                          Uwzględnij wszystkie obrazki.

                          Numeruj wiersze od góry do dołu, a kolumny od lewej
                          do prawej, zaczynając od 1.

                          Dla każdego obrazka określ, czy spełnia warunek pytania:
                          true - poprawna odpowiedź
                          false - niepoprawna odpowiedź

                          Zwróć wyłącznie JSON w formacie:

                          {
                              "pytanie": "treść pytania",
                              "odpowiedzi": [
                                  {"wiersz": 1, "kolumna": 1, "wynik": true},
                                  {"wiersz": 1, "kolumna": 2, "wynik": false},
                                  {"wiersz": 2, "kolumna": 1, "wynik": true},
                                  {"wiersz": 2, "kolumna": 2, "wynik": false}
                              ]
                          }

                          
                          Jeśli nie możesz ocenić obrazka, ustaw wynik na null.
                          Nie dodawaj żadnego tekstu poza JSON.
                          """
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": f"data:{mime_type};base64,{image_base64}"
                    }
                }
            ]
        }
    ],
    max_completion_tokens=1024,
)

print(response.choices[0].message.content)
