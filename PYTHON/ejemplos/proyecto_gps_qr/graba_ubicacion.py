import libreria_javv as lib
# En un bucle para múltiples entradas
while True:
    print("\n--- Registrar nueva ubicación ---")
    lib.grabaUbicacion()
    continuar = input("\n¿Deseas registrar otra ubicación? (s/n): ").lower()
    if continuar != 's':
        break