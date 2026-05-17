# =====================================================================
# EJERCICIO 4: AUDITORÍA DE REGISTROS
# =====================================================================

print("--- Inicio de Auditoría ---")

# Bucle for con range(1, 51) para auditar exactamente del 1 al 50
for registro in range(1, 51):
    
    # 1. Filtro de Omisión: Saltar múltiplos de 3 (registros corruptos)
    if registro % 3 == 0:
        continue
        
    # 2. Protocolo de Parada: Detener todo si se detecta el 42 (brecha de seguridad)
    if registro == 42:
        print("¡ALERTA! Brecha de seguridad detectada en el registro 42. Deteniendo...")
        break
        
    # 3. Resto de los casos: Procesamiento normal
    print(f"Procesando registro ID: {registro}")

print("--- Auditoría Finalizada ---")