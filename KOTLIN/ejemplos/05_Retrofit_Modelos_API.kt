// 05 - Patrón Retrofit (modelos + interfaz + cliente)
// Nota: ejemplo didáctico. Requiere dependencias Retrofit/Gson y permisos/configuración Android.

package com.example.appapilogin

import retrofit2.Response
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST

// Modelos
data class Persona(
    var idPersona: Int,
    var nomPersona: String,
    var apePersona: String,
    var edad: Int
)

data class Datos(val ok: Boolean, val mensaje: String? = null)

// Interfaz API
interface Funciones {
    @GET("ListadoPersonas")
    suspend fun listadoPersonas(): Response<Datos>

    @POST("InsertarPersona")
    suspend fun insertarPersona(@Body persona: Persona): Response<Datos>
}

// Cliente singleton
object RetrofitCliente {
    private const val LOCALHOST = "192.168.56.1"
    private const val PUERTO = "5017"

    val ruta: Funciones = Retrofit.Builder()
        .baseUrl("http://$LOCALHOST:$PUERTO/")
        .addConverterFactory(GsonConverterFactory.create())
        .build()
        .create(Funciones::class.java)
}

// Uso típico (desde corrutina):
// val response = RetrofitCliente.ruta.listadoPersonas()
// if (response.isSuccessful) { ... }