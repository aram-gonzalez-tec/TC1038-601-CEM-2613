
with open("noticia.txt", "r", encoding="utf8") as f:
    palabras = {}
    for línea in f:
        for palabra in línea.lower().strip().split():
            # if palabra in palabras:
            #     palabras[palabra] += 1
            # else:
            #     palabras[palabra] = 1
            palabras[palabra] = palabras.get(palabra, 0) + 1