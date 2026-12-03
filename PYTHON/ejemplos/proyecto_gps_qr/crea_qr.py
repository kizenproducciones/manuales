import libreria_javv as lib
link=input("Introduce el link que deseas convertir a QR: ")
archivo=input("Introduce el nombre del archivo QR (sin extensión): ")   
if lib.creaQR(link, archivo):
    print(f"Código QR creado exitosamente. en el archivo {archivo}.png")
else:
    print("Ocurrió un error al crear el código QR.")

