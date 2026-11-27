with open("escritura.txt", "w", encoding="utf8") as f:
    f.write("Hola\n")
    f.write("mundo")
    
    lista = ["uno", "dos", "tres"]
    f.writelines(lista)
    