// 01 - Fundamentos Kotlin

fun main() {
    // val = inmutable, var = mutable
    val nombre: String = "Ana"
    var edad: Int = 20
    edad += 1

    // Null safety
    val apellido: String? = null
    val largoApellido = apellido?.length ?: 0

    // String templates
    println("Hola $nombre, edad $edad")
    println("Largo apellido: $largoApellido")

    // If como expresión
    val estado = if (edad >= 18) "Mayor de edad" else "Menor de edad"
    println(estado)

    // When
    val opcion = 2
    when (opcion) {
        1 -> println("Listar")
        2 -> println("Insertar")
        else -> println("Opción inválida")
    }

    // Conversión segura
    val input = "123"
    val numero = input.toIntOrNull() ?: 0
    println("Número: $numero")
}