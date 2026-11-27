f = open("ejemplo.txt", "r", encoding="utf8")
# contenido = f.read() # No usar con archivos grandes
# print(contenido)

# línea = f.readline()
# print(línea)
# línea = f.readline()
# print(línea)

# líneas = f.readlines() # No usar con archivos grandes
# print(líneas)

for línea in f: # Lee el archivo línea por línea hasta llegar al final
    print(línea)

f.close()