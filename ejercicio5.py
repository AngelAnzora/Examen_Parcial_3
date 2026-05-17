# =====================================================================
# EJERCICIO 5: PRIVACIDAD DE USUARIOS
# =====================================================================

print("--- Formateo de Privacidad ---")

# 1. Pide al usuario su nombre completo
nombre_completo = input("Ingrese su nombre y apellido: ")

# 2. Conviértelo en una lista usando split() y usa Slicing con paso negativo [::-1]
lista_invertida = nombre_completo.split()[::-1]

print("\nFormato aplicado:")

# 3. Implementa un for anidado
# El primer bucle recorre las palabras de la lista invertida
for palabra in lista_invertida:
    
    palabra_formateada = ""
    
    # El segundo bucle recorre cada letra de esa palabra
    for letra in palabra:
        # Concatenamos la letra seguida de un punto
        palabra_formateada += letra + "."
        
    # Imprimimos la palabra quitando el punto extra del final usando Slicing
    print(palabra_formateada[:-1])

print("\n--- Proceso finalizado ---")