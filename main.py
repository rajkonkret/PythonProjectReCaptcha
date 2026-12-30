import ollama

def analizuj_obraz(plik, pytanie):
    response = ollama.chat(
        model="gemma4:e4b",
        messages=[
            {
                "role": "user",
                "content": pytanie,
                "images": [plik]
            }
        ]
    )

    return response.message.content


# wynik = analizuj_obraz(
#     "produkt.png",
#     "wyciagnij pytnie z obrazka"
# )

wynik2 = analizuj_obraz(
    "produkt.png",
"""Analyze the provided image containing a grid of animal pictures.

Identify the animals that naturally live in the habitat shown in the reference image.
""")

# print(wynik)
print(wynik2)