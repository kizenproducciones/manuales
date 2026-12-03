import libreria_javv

dd, mm, yyyy = libreria_javv.obtenerFecha()
hh, mn, ss, ms = libreria_javv.obtenerHora()
lat, lon = libreria_javv.obtener_ubicacion_ip()  
ubicacion = libreria_javv.elijeUbicacion()
if ubicacion:
    libreria_javv.limpiarPantalla()
    libreria_javv.grabaRegistro(dd, mm, yyyy, hh, mn, ss, ms, lat, lon,ubicacion)
    # print(f"Ubicación elegida: {ubicacion}")

# libreria_javv.presentaUbicaciones()
# libreria_javv.grabaRegistro(dd, mm, yyyy, hh, mn, ss, ms, lat, lon,ubicacion)
# ubicacion = input("Ingresa la ubicación que deseas guardar en el registro: ")
# Mostrar fecha y hora
# libreria_javv.presentaFechaHora(hh, mn, ss, ms, dd, mm, yyyy)
# libreria_javv.presentaGPS(lat, lon)
# Guardar archjivo con nombre personalizado
# nombre_archivo = libreria_javv.generaNombreArchivo(dd, mm, yyyy, hh, mn, ss, ms, lat, lon)
# print(f"Nombre generado: {nombre_archivo}")
# libreria_javv.guardarEnJSONConNombre(dd, mm, yyyy, hh, mn, ss, ms, lat, lon, nombre_archivo)
# libreria_javv.ingresaUbicacion()
# ubicacion_a_eliminar = input("Ingresa la ubicación que deseas eliminar: ")
# libreria_javv.eliminaUbicacion(ubicacion_a_eliminar)
# libreria_javv.presentaUbicaciones()

