from datetime import datetime

with open("bitácora.txt", "a", encoding="utf8") as f:
    ahora = datetime.now().strftime("%Y-%m-%d %H:%M")
    mensaje = input("Ingresa el mensaje para la bitácora: ")
    f.write(f"{ahora} - {mensaje}\n")