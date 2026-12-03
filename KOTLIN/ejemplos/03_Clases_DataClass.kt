// 03 - Clases y data class

data class Persona(
    var idPersona: Int,
    var nomPersona: String,
    var apePersona: String,
    var edad: Int
)

class Calculadora {
    fun sumar(a: Int, b: Int): Int = a + b
}

fun main() {
    val p1 = Persona(1, "Ana", "Vera", 25)
    val p2 = p1.copy(edad = 26) // data class: copia con cambios

    println(p1)
    println(p2)
    println("Nombre completo: ${p1.nomPersona} ${p1.apePersona}")

    val calc = Calculadora()
    println("2 + 3 = ${calc.sumar(2, 3)}")
}