// 02 - Funciones y colecciones

fun saludar(nombre: String = "Invitado"): String = "Hola, $nombre"

fun esPar(n: Int): Boolean = n % 2 == 0

fun main() {
    println(saludar())
    println(saludar("Ana"))

    val numeros = listOf(1, 2, 3, 4, 5, 6)
    val pares = numeros.filter { esPar(it) }
    val dobles = numeros.map { it * 2 }
    val suma = numeros.sum()

    println("Pares: $pares")
    println("Dobles: $dobles")
    println("Suma: $suma")

    // Recorrer
    for ((index, valor) in numeros.withIndex()) {
        println("[$index] = $valor")
    }

    // Mutable list
    val nombres = mutableListOf("Ana", "Luis")
    nombres.add("Marta")
    println(nombres)
}