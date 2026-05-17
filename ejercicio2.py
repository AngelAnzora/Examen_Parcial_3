# =====================================================================
# EJERCICIO 2: TERMINAL DE COBRO SEGURO
# =====================================================================
from decimal import Decimal

total_acumulado = Decimal('0.00')
print("--- Sistema de Cobro Seguro ---")

# Bucle while indefinido para solicitar precios
while True:
    entrada = input("Ingrese el precio (digite 0 para salir): ")
    
    try:
        # Validamos si es texto usando float (lanza ValueError si es texto)
        validador = float(entrada)
        
        # Procesamos con Decimal para asegurar la precisión bancaria
        precio = Decimal(entrada)
        
        # Condición de salida si ingresa 0
        if precio == Decimal('0'):
            break
            
        total_acumulado += precio
        
    # Captura específica del error ValueError (como pide la rúbrica)
    except ValueError:
        print("Advertencia: Ha ingresado texto. Por favor, ingrese un número.")

# Mostrar total usando f-string
print(f"\nTotal acumulado: ${total_acumulado:.2f}")