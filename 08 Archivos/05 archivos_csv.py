import csv

with open("alumnos.csv", "r", encoding="utf8") as f:
    # reader = csv.reader(f)
    reader = csv.DictReader(f)
    for fila in reader:
        print(fila["matrícula"])
        
with open("alumnos.csv", "a", encoding="utf8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=["matrícula", "nombre", "calificación final"])
    writer.writerow({
        "matrícula": 478492,
        "nombre": "Diego",
        "calificación final": 85
    })