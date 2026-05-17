# =====================================================================
# EJERCICIO 3: SENSOR IoT
# =====================================================================

print("--- Monitoreo de Sensor Industrial ---")

# 1. Almacenar 5 lecturas de temperatura en una lista
temperaturas = []

# Pedimos los 5 datos al usuario usando un for sencillo
for i in range(5):
    temp = int(input(f"Ingrese la temperatura {i+1} (número entero): "))
    temperaturas.append(temp)

print("\n--- Análisis de Alertas ---")

# 2. Iterar la lista y usar match-case
for temp in temperaturas:
    match temp:
        case 0:
            print(f"[{temp}°C] -> Alerta: Punto de Congelación")
        case 100:
            print(f"[{temp}°C] -> Alerta: Punto de Ebullición")
        case _:
            # Caso por defecto con operador ternario interno para rango 10 a 30
            estado = "Estado: Estable" if 10 <= temp <= 30 else "Estado: Crítico"
            print(f"[{temp}°C] -> {estado}")