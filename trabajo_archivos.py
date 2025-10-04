# ============================================
# Trabajo con Archivos de Texto en Python
# ============================================

# Definimos el nombre del archivo
file_name = "my_notes.txt"

# ==============================
# Escritura de Archivo de Texto
# ==============================

# Modo de apertura: "w" para escritura (write)
# Si el archivo no existe, se crea; si existe, se sobrescribe
archivo_escritura = open(file_name, "w")

# Método write(): escribir líneas de texto
archivo_escritura.write("Nota 1: Estoy aprendiendo Python y el manejo de archivos.\n")
archivo_escritura.write("Nota 2: Con write() puedo escribir texto en el archivo.\n")

# Método writelines(): escribir varias líneas a partir de una lista
notas_adicionales = [
    "Nota 3: readline() permite leer el archivo línea por línea.\n",
    "Nota 4: Es importante cerrar el archivo con close().\n",
    "Nota 5: Practicar con archivos mejora mis habilidades de programación.\n"
]
archivo_escritura.writelines(notas_adicionales)

# Cerramos el archivo de escritura
archivo_escritura.close()

print(">>> Se han escrito las notas en el archivo 'my_notes.txt'.\n")


# ==============================
# Lectura de Archivo de Texto
# ==============================

# Modo de apertura: "r" para lectura (read)
archivo_lectura = open(file_name, "r")

print("Contenido del archivo leído línea por línea:\n")

# Método readline(): lee una línea a la vez
linea = archivo_lectura.readline()
while linea:  # Mientras existan líneas en el archivo
    print(linea.strip())  # strip() elimina los saltos de línea adicionales
    linea = archivo_lectura.readline()

# Cerramos el archivo de lectura
archivo_lectura.close()

print("\n>>> Lectura finalizada y archivo cerrado correctamente.")
