# =====================================================================
# EJERCICIO 1: CLASIFICACIÓN DE PAQUETES 
# =====================================================================

# 1. Solicitar la etiqueta
tracking_code = input("Ingrese la etiqueta de rastreo (AÑO-CATEGORIA-PAIS): ")

# 2. Validación usando la evaluación booleana (if variable:) como pide la rúbrica
# En Python, si la variable está vacía ("") o es None, se evalúa como False.
if not tracking_code:
    print("Error: La entrada no puede estar vacía. Programa finalizado.")
    exit()

# 3. 
# "2024-" son los primeros 5 caracteres. "-SV" son los últimos 3.
# Cortamos desde el índice 5 hasta el -3.
categoria = tracking_code[5:-3]
print(f"Categoría del paquete: {categoria}")

# 4. Operador Ternario puro usando slicing en lugar de .endswith()
# Tomamos los últimos dos caracteres con [-2:]
resultado_ruta = "Ruta Local" if tracking_code[-2:] == "SV" else "Ruta Internacional"

print(resultado_ruta)