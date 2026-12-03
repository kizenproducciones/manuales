# Manual Kotlin — Síntesis Didáctica y Práctica

> **Descripción:** Manual normalizado con formato profesional para consulta y mantenimiento.
>
> **Metadatos**
> - Versión: 1.0
> - Fecha: 2026-12-03
> - Estado: Vigente
> - Origen de datos: `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes, técnicos y desarrolladores |
| Alcance | Contenido del manual y sus ejemplos asociados en la carpeta del área |
| Prerrequisitos | Conocimientos base del tema tratado en el manual |
| Cómo usar este manual | Revisar la ficha, seguir el índice y consultar las secciones técnicas según necesidad |


> **Fuente base:** `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 4-TNT-CSOF-MET-MED-CUL\TNT`  
> **Contexto de los materiales:** Taller de Nuevas Tecnologías (TNT), con énfasis en Android/Kotlin, Activities, Fragments, UI, persistencia, consumo de APIs con Retrofit y proyectos prácticos.  
> **Objetivo:** Manual de mano para entender Kotlin y los patrones más usados en los proyectos TNT.

---

## Índice

1. [Cómo usar este manual](#1-cómo-usar-este-manual)
2. [Qué es Kotlin y dónde se usa](#2-qué-es-kotlin-y-dónde-se-usa)
3. [Estructura básica y sintaxis](#3-estructura-básica-y-sintaxis)
4. [Variables, tipos y null safety](#4-variables-tipos-y-null-safety)
5. [Operadores y control de flujo](#5-operadores-y-control-de-flujo)
6. [Funciones](#6-funciones)
7. [Clases, objetos y data classes](#7-clases-objetos-y-data-classes)
8. [Colecciones y lambdas](#8-colecciones-y-lambdas)
9. [Kotlin en Android: patrones TNT](#9-kotlin-en-android-patrones-tnt)
10. [Fragments, navegación y UI](#10-fragments-navegación-y-ui)
11. [Consumo de APIs con Retrofit y corrutinas](#11-consumo-de-apis-con-retrofit-y-corrutinas)
12. [Persistencia de datos en Kotlin](#12-persistencia-de-datos-en-kotlin)
13. [Permisos, GPS y buenas prácticas](#13-permisos-gps-y-buenas-prácticas)
14. [Chuleta rápida](#14-chuleta-rápida)

---

## 1. Cómo usar este manual

| Si necesitas... | Ve a... |
|---|---|
| Aprender Kotlin desde cero | Secciones 3–8 |
| Entender código Android visto en TNT | Secciones 9–10 |
| Entender login/listados con API | Sección 11 |
| Guardar datos localmente o conectar SQL Server | Sección 12 |
| Permisos, ubicación y buenas prácticas | Sección 13 |
| Repaso rápido | Sección 14 |

### Ejemplos de apoyo

La carpeta `ejemplos/` contiene código de referencia:

- `01_Fundamentos.kt` — variables, tipos, control de flujo.
- `02_Funciones_Colecciones.kt` — funciones, listas, lambdas.
- `03_Clases_DataClass.kt` — clases, data classes, objetos.
- `04_Android_Activity_Basica.kt` — Activity, vistas, eventos.
- `05_Retrofit_Modelos_API.kt` — modelos, interfaz Retrofit, cliente.
- `06_Persistencia_SQLite_SQLServer.kt` — ideas de persistencia.

---

## 2. Qué es Kotlin y dónde se usa

**Kotlin** es un lenguaje moderno, conciso y seguro, interoperable con Java. En los materiales TNT se usa principalmente para **desarrollo Android**.

### Ventajas prácticas

| Ventaja | Qué significa |
|---|---|
| Conciso | Menos código repetitivo que Java |
| Null safety | Ayuda a evitar `NullPointerException` |
| Interoperable | Funciona con librerías Java/Android |
| Expresivo | Data classes, lambdas, `when`, corrutinas |

### Dónde aparece en TNT

- Activities con botones, textos y eventos.
- Navegación entre pantallas con `Intent`.
- Fragments para modular la UI.
- Modelos de datos (`data class`).
- Consumo de APIs con Retrofit y funciones `suspend`.
- Persistencia local con SQLite y patrones de acceso a SQL Server vía API.
- Proyectos Android con Gradle.

---

## 3. Estructura básica y sintaxis

### 3.1 Hola mundo

```kotlin
fun main() {
    println("Hola, Kotlin")
}
```

### 3.2 Paquetes e imports

```kotlin
package com.example.appapilogin

import android.content.Intent
import android.widget.Button
```

- `package`: organiza el código.
- `import`: trae clases/funciones de otros paquetes.

### 3.3 Comentarios

```kotlin
// Comentario de una línea

/* Comentario
   de varias líneas */

/**
 * Comentario KDoc para documentar funciones o clases.
 */
```

### 3.4 Bloques y punto y coma

- Los bloques usan `{ ... }`.
- El `;` normalmente no es necesario al final de línea.
- Kotlin es sensible a mayúsculas/minúsculas: `Nombre` y `nombre` son distintos.

---

## 4. Variables, tipos y null safety

![Kotlin Null Safety](./img/null_safety_kotlin.svg)

*Cómo leer el diagrama: compara tipos no nulos, anulables y operadores seguros (`?.`, `?:`, `!!`).*

- **Para qué sirve:** evitar errores de nulidad en compilación y runtime.
- **Cuándo usarlo:** al modelar datos, recibir API responses o trabajar con Java interop.
- **Error común:** usar `!!` sin validar que el valor realmente existe.

### 4.1 `val` y `var`

```kotlin
val nombre = "Ana"   // inmutable: no se reasigna
var edad = 20        // mutable: se puede reasignar
edad = 21
```

**Regla práctica:** usa `val` por defecto; usa `var` solo si el valor cambiará.

### 4.2 Tipos comunes

| Tipo | Ejemplo | Descripción |
|---|---|---|
| `Int` | `10` | Entero |
| `Long` | `10L` | Entero largo |
| `Double` | `1.75` | Decimal doble precisión |
| `Float` | `1.75f` | Decimal simple |
| `Boolean` | `true` | Lógico |
| `String` | `"Hola"` | Texto |
| `Char` | `'A'` | Carácter |

Kotlin puede inferir tipos:

```kotlin
val ciudad = "Concepción"      // String inferido
val activo: Boolean = true      // tipo explícito
```

### 4.3 Null safety

Kotlin distingue tipos normales y anulables.

```kotlin
var nombre: String = "Ana"
// nombre = null // Error de compilación

var apellido: String? = "Vera"
apellido = null // OK
```

#### Operadores útiles

```kotlin
val largo = apellido?.length            // safe call: null si apellido es null
val largoSeguro = apellido?.length ?: 0 // Elvis: valor por defecto
val texto = apellido!!.length           // not-null assertion: lanza excepción si es null
```

| Operador | Uso | Cuidado |
|---|---|---|
| `?` | Declara tipo anulable | Permite `null` |
| `?.` | Llamada segura | No lanza NPE si es null |
| `?:` | Valor por defecto | Muy útil para fallback |
| `!!` | Fuerza no nulo | Evitar si no estás seguro |

### 4.4 Strings

```kotlin
val nombre = "Ana"
val edad = 25
println("Hola $nombre, tienes $edad años")
println("El próximo año tendrás ${edad + 1}")
```

### 4.5 Conversiones

```kotlin
val texto = "123"
val numero = texto.toInt()          // 123
val decimal = "3.14".toDouble()     // 3.14
val valor = numero.toString()       // "123"
```

En Android, es común leer texto de un `EditText`:

```kotlin
val edadTexto = txtEdad.text.toString()
val edad = edadTexto.toIntOrNull() ?: 0
```

---

## 5. Operadores y control de flujo

### 5.1 Operadores

| Tipo | Ejemplos |
|---|---|
| Aritméticos | `+ - * / %` |
| Comparación | `== != > < >= <=` |
| Lógicos | `&& || !` |
| Asignación | `= += -= *= /=` |

### 5.2 `if`

```kotlin
val edad = 18
if (edad >= 18) {
    println("Mayor de edad")
} else {
    println("Menor de edad")
}
```

`if` también puede devolver valor:

```kotlin
val estado = if (edad >= 18) "Adulto" else "Menor"
```

### 5.3 `when`

`when` es como un `switch` más potente.

```kotlin
val opcion = 2
when (opcion) {
    1 -> println("Listar")
    2 -> println("Insertar")
    3 -> println("Salir")
    else -> println("Opción inválida")
}
```

También sirve con rangos o condiciones:

```kotlin
val nota = 85
val resultado = when {
    nota >= 90 -> "Excelente"
    nota >= 60 -> "Aprobado"
    else -> "Reprobado"
}
```

### 5.4 Bucles

```kotlin
for (i in 1..5) println(i)        // 1 a 5
for (i in 0 until 5) println(i)   // 0 a 4
for (i in 5 downTo 1) println(i)  // 5 a 1

var x = 0
while (x < 3) {
    println(x)
    x++
}
```

---

## 6. Funciones

### 6.1 Función básica

```kotlin
fun saludar(nombre: String): String {
    return "Hola, $nombre"
}
```

### 6.2 Función de una línea

```kotlin
fun sumar(a: Int, b: Int): Int = a + b
```

### 6.3 Parámetros y valores por defecto

```kotlin
fun saludar(nombre: String = "Invitado") {
    println("Hola, $nombre")
}

saludar()        // Hola, Invitado
saludar("Ana")   // Hola, Ana
```

### 6.4 Funciones en Android

```kotlin
fun cargaMensaje(mensaje: String) {
    Toast.makeText(this@MainActivity, mensaje, Toast.LENGTH_SHORT).show()
}
```

- `this@MainActivity` indica el contexto de la Activity.
- `Toast` muestra un mensaje corto en pantalla.

### 6.5 Funciones `suspend`

Las funciones `suspend` se usan con corrutinas para operaciones asíncronas, como llamadas a red o acceso a base de datos.

```kotlin
suspend fun obtenerPersonas(): Response<Datos> {
    return RetrofitCliente.ruta.ListadoPersonas()
}
```

---

## 7. Clases, objetos y data classes

### 7.1 Clase simple

```kotlin
class Persona(val nombre: String, var edad: Int) {
    fun saludar() {
        println("Hola, soy $nombre")
    }
}

val p = Persona("Ana", 25)
p.saludar()
```

### 7.2 `data class`

Muy usada en TNT para modelos de API o datos.

```kotlin
data class Persona(
    var idPersona: Int,
    var nomPersona: String,
    var apePersona: String,
    var edad: Int
)
```

`data class` genera automáticamente comportamiento útil como `toString()`, `equals()`, `hashCode()` y `copy()`.

### 7.3 `object`

Crea un singleton (una sola instancia).

```kotlin
object RetrofitCliente {
    var localhost = "192.168.56.1"
    var puerto = "5017"
}
```

Se usa en TNT para centralizar el cliente Retrofit o datos globales.

### 7.4 Herencia básica

```kotlin
open class Animal(val nombre: String) {
    open fun sonido() = "..."
}

class Perro(nombre: String) : Animal(nombre) {
    override fun sonido() = "Guau"
}
```

En Android, una Activity hereda de `AppCompatActivity`:

```kotlin
class MainActivity : AppCompatActivity() { /* ... */ }
```

### 7.5 Companion object

Permite miembros asociados a la clase, similar a estáticos en Java.

```kotlin
class Constantes {
    companion object {
        const val BASE_URL = "http://192.168.56.1:5017/"
    }
}
```

---

## 8. Colecciones y lambdas

### 8.1 Listas

```kotlin
val numeros = listOf(1, 2, 3, 4)       // inmutable
val mutable = mutableListOf("Ana", "Luis")
mutable.add("Marta")
```

### 8.2 Mapas

```kotlin
val edades = mapOf("Ana" to 25, "Luis" to 30)
println(edades["Ana"])
```

### 8.3 Recorrer

```kotlin
for (n in numeros) println(n)

numeros.forEach { println(it) }
```

### 8.4 Lambdas y operaciones útiles

```kotlin
val pares = numeros.filter { it % 2 == 0 }
val dobles = numeros.map { it * 2 }
val suma = numeros.sum()
val mayor = numeros.maxOrNull()
val existe = numeros.any { it > 3 }
val primero = numeros.firstOrNull { it > 2 }
```

| Función | Qué hace |
|---|---|
| `filter` | Filtra elementos |
| `map` | Transforma elementos |
| `forEach` | Recorre |
| `any` | ¿Existe alguno? |
| `firstOrNull` | Primer elemento que cumple, o null |
| `sortedBy` | Ordena por criterio |

### 8.5 Ejemplo práctico

```kotlin
data class Usuario(val nombre: String, val edad: Int)

val usuarios = listOf(
    Usuario("Ana", 25),
    Usuario("Luis", 17),
    Usuario("Marta", 30)
)

val mayores = usuarios.filter { it.edad >= 18 }.map { it.nombre }
println(mayores) // [Ana, Marta]
```

---

## 9. Kotlin en Android: patrones TNT

### 9.1 Activity básica

Una Activity es una pantalla de la app.

```kotlin
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContentView(R.layout.activity_main)

        ViewCompat.setOnApplyWindowInsetsListener(findViewById(R.id.main)) { v, insets ->
            val systemBars = insets.getInsets(WindowInsetsCompat.Type.systemBars())
            v.setPadding(systemBars.left, systemBars.top, systemBars.right, systemBars.bottom)
            insets
        }

        val txt = findViewById<EditText>(R.id.idTexto)
        val btn = findViewById<Button>(R.id.idBoton)

        btn.setOnClickListener {
            cargaMensaje(txt.text.toString())
        }
    }

    fun cargaMensaje(mensaje: String) {
        Toast.makeText(this@MainActivity, mensaje, Toast.LENGTH_SHORT).show()
    }
}
```

### 9.2 Conceptos clave

| Elemento | Rol |
|---|---|
| `onCreate` | Punto inicial de la Activity |
| `setContentView` | Carga el layout XML |
| `findViewById` | Obtiene una vista del layout |
| `setOnClickListener` | Responde al clic |
| `Toast` | Mensaje corto en pantalla |
| `Intent` | Navega entre Activities o acciones |
| `finish()` | Cierra la Activity actual |

### 9.3 Navegación con Intent

```kotlin
btnLogin.setOnClickListener {
    startActivity(Intent(this, Login::class.java))
    finish()
}
```

- `Intent(this, Login::class.java)` indica la pantalla destino.
- `startActivity(...)` la abre.
- `finish()` cierra la Activity actual, según el flujo deseado.

### 9.4 Pasar datos entre Activities

```kotlin
// Activity origen
val intent = Intent(this, DetalleActivity::class.java)
intent.putExtra("nombre", "Ana")
startActivity(intent)

// Activity destino
val nombre = intent.getStringExtra("nombre") ?: "Sin nombre"
```

### 9.5 Ciclo de vida básico

| Método | Cuándo ocurre |
|---|---|
| `onCreate` | Se crea la Activity |
| `onStart` | Se vuelve visible |
| `onResume` | El usuario puede interactuar |
| `onPause` | Pierde foco parcial |
| `onStop` | Ya no es visible |
| `onDestroy` | Se destruye |

### 9.6 Patrón de menú con botones

Patrón frecuente en TNT: una Activity principal con botones que abren otras pantallas.

```kotlin
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val btnPersonas = findViewById<Button>(R.id.btnPersonas)
        val btnUsuarios = findViewById<Button>(R.id.btnUsuarios)

        btnPersonas.setOnClickListener {
            startActivity(Intent(this, ListadoPersonas::class.java))
        }
        btnUsuarios.setOnClickListener {
            startActivity(Intent(this, ListadoUsuarios::class.java))
        }
    }
}
```

---

## 10. Fragments, navegación y UI

### 10.1 Qué es un Fragment

Un **Fragment** es una porción reutilizable de interfaz y lógica dentro de una Activity. Permite construir pantallas modulares.

| Concepto | Activity | Fragment |
|---|---|---|
| Rol | Pantalla completa | Parte de una pantalla |
| Ciclo de vida | Propio | Asociado a la Activity |
| Reutilización | Limitada | Alta |
| Uso típico | Contenedor principal | Secciones, tabs, componentes |

### 10.2 Fragment básico

```kotlin
class AzulFragment : Fragment() {
    override fun onCreateView(
        inflater: LayoutInflater,
        container: ViewGroup?,
        savedInstanceState: Bundle?
    ): View? {
        return inflater.inflate(R.layout.fragment_azul, container, false)
    }
}
```

### 10.3 Cargar un Fragment desde una Activity

```kotlin
supportFragmentManager.beginTransaction()
    .replace(R.id.contenedorFragment, AzulFragment())
    .commit()
```

### 10.4 Comunicación y eventos

- La Activity puede coordinar fragments.
- Los fragments acceden a la Activity con `requireActivity()` o `activity`.
- Para UI moderna, se recomienda ViewBinding/DataBinding y, en proyectos más avanzados, Navigation Component.

### 10.5 Componentes UI frecuentes en TNT

| Componente | Uso |
|---|---|
| `EditText` | Entrada de texto |
| `Button` | Acción del usuario |
| `TextView` | Mostrar texto |
| `ListView` / `RecyclerView` | Listados |
| `Spinner` | Selección de opciones |
| `ImageView` | Imágenes |
| `Toast` | Mensaje corto |

### 10.6 Ejemplo: leer datos de formulario

```kotlin
val nombre = findViewById<EditText>(R.id.txtNombre).text.toString().trim()
val edad = findViewById<EditText>(R.id.txtEdad).text.toString().toIntOrNull()

if (nombre.isEmpty() || edad == null) {
    Toast.makeText(this, "Completa los datos correctamente", Toast.LENGTH_SHORT).show()
    return@setOnClickListener
}
```

---

## 11. Consumo de APIs con Retrofit y corrutinas

![Retrofit y corrutinas en Kotlin](./img/retrofit_corrutinas.svg)

*Cómo leer el diagrama: la UI dispara una corrutina, Retrofit ejecuta la llamada y el resultado vuelve como estado a la UI.*

- **Para qué sirve:** integrar APIs de forma asíncrona y legible.
- **Cuándo usarlo:** en apps Android/cliente que consumen servicios REST.
- **Error común:** bloquear el hilo principal o no manejar estados de carga/error.

En TNT aparece un patrón común: **data class + interfaz Retrofit + cliente Retrofit + llamadas suspend + corrutinas**.

### 11.1 Modelo (data class)

```kotlin
data class Persona(
    var idPersona: Int,
    var nomPersona: String,
    var apePersona: String,
    var edad: Int
)
```

### 11.2 Respuesta de API

```kotlin
data class Datos(
    var respuesta: String,
    var mensaje: String,
    var lista: List<Persona>
)
```

### 11.3 Interfaz de API

```kotlin
interface Funciones {
    @GET("ListadoPersonas")
    suspend fun ListadoPersonas(): Response<Datos>

    @POST("InsertarPersona")
    suspend fun InsertarPersona(@Body persona: Persona): Response<Datos>
}
```

- `@GET`, `@POST`: método HTTP y endpoint.
- `@Body`: envía objeto en el cuerpo de la petición.
- `suspend`: función para corrutinas (llamada asíncrona/no bloqueante).

### 11.4 Cliente Retrofit

```kotlin
object RetrofitCliente {
    var localhost = "192.168.56.1"
    var puerto = "5017"

    var ruta = Retrofit.Builder()
        .baseUrl("http://$localhost:$puerto/")
        .addConverterFactory(GsonConverterFactory.create())
        .build()
        .create(Funciones::class.java)
}
```

### 11.5 Llamada desde una Activity

```kotlin
lifecycleScope.launch {
    try {
        val response = RetrofitCliente.ruta.ListadoPersonas()
        if (response.isSuccessful) {
            val datos = response.body()
            val personas = datos?.lista ?: emptyList()
            Toast.makeText(this@MainActivity, "Registros: ${personas.size}", Toast.LENGTH_SHORT).show()
        } else {
            Toast.makeText(this@MainActivity, "Error HTTP ${response.code()}", Toast.LENGTH_SHORT).show()
        }
    } catch (e: Exception) {
        Toast.makeText(this@MainActivity, "Error de red: ${e.message}", Toast.LENGTH_LONG).show()
    }
}
```

### 11.6 Flujo típico

```text
UI (Activity/Fragment)
  -> lifecycleScope.launch
  -> función suspend Retrofit
  -> API HTTP
  -> Response JSON
  -> Gson mapea a data class
  -> UI muestra resultado
```

### 11.7 Puntos a revisar

- IP/puerto correctos (emulador vs dispositivo físico).
- Permiso de Internet en `AndroidManifest.xml`: `<uses-permission android:name="android.permission.INTERNET" />`.
- En HTTP local, puede requerirse configuración de tráfico claro (`usesCleartextTraffic`) según el caso.
- Manejar errores de red y respuestas no exitosas.
- Ejecutar llamadas en corrutinas (`lifecycleScope.launch`), nunca bloqueando el hilo principal.

---

## 12. Persistencia de datos en Kotlin

![Infografía: persistencia en Kotlin](./img/infografia_persistencia_kotlin.svg)

*Infografía didáctica: estrategias de persistencia en Kotlin/Android.*

La **persistencia** permite conservar datos después de cerrar la app o el proceso. En Kotlin la estrategia depende del contexto: **Android** (local en dispositivo o API remota) o **Kotlin/JVM** (archivos, BD directa, servicios).

### 12.1 Mapa mental: elegir estrategia

| Escenario | Opción recomendada | Notas |
|---|---|---|
| Configuración simple clave-valor (Android) | SharedPreferences / DataStore | Preferir DataStore en apps nuevas |
| Archivos internos (Android) | `openFileOutput` / `filesDir` | Datos privados de la app |
| Objetos/JSON local | JSON + archivo / DataStore / Room | Serializable con kotlinx.serialization, Moshi o Gson |
| Datos estructurados locales (Android) | Room (sobre SQLite) | Recomendado para CRUD, consultas, migraciones |
| SQLite directo (aprendizaje/legado) | `SQLiteOpenHelper` | Útil para entender base; Room abstrae mejor |
| Base corporativa SQL Server | API REST + Retrofit | Android no debe exponer credenciales de BD |
| Kotlin/JVM escritorio/servidor | JDBC, Exposed, SQLDelight | Conexión directa viable en red controlada |

### 12.2 Archivos y almacenamiento interno (Android)

```kotlin
// Escribir archivo interno
context.openFileOutput("nota.txt", Context.MODE_PRIVATE).bufferedWriter().use {
    it.write("Hola persistencia")
}

// Leer
val texto = context.openFileInput("nota.txt").bufferedReader().use { it.readText() }
```

Para caché usa `cacheDir`; para archivos internos persistentes, `filesDir`. Para JSON en archivo, combina con una librería de serialización.

### 12.3 SharedPreferences y DataStore

**SharedPreferences** (simple, legado):

```kotlin
val prefs = context.getSharedPreferences("app_prefs", Context.MODE_PRIVATE)
prefs.edit().putString("usuario", "Ana").putInt("edad", 25).apply()
val usuario = prefs.getString("usuario", "")
```

**DataStore** (recomendado, asíncrono, seguro con corrutinas/Flow):

```kotlin
// build.gradle: implementation("androidx.datastore:datastore-preferences:1.1.1")
val Context.dataStore by preferencesDataStore(name = "settings")
val USUARIO = stringPreferencesKey("usuario")

suspend fun guardarUsuario(context: Context, nombre: String) {
    context.dataStore.edit { it[USUARIO] = nombre }
}

val usuarioFlow: Flow<String> = context.dataStore.data.map { it[USUARIO] ?: "" }
```

### 12.4 JSON y serialización

```kotlin
// kotlinx.serialization
@Serializable
data class Persona(val id: Int, val nombre: String, val edad: Int)

val json = Json.encodeToString(Persona(1, "Ana", 25))
val persona = Json.decodeFromString<Persona>(json)
```

Con Gson: `Gson().toJson(obj)` / `fromJson(json, Tipo::class.java)`. Valida datos al deserializar y maneja excepciones.

### 12.5 SQLite con `SQLiteOpenHelper` (fundamentos)

```kotlin
class DBHelper(context: Context) : SQLiteOpenHelper(context, "app.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("""
            CREATE TABLE persona (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                edad INTEGER NOT NULL
            )
        """.trimIndent())
    }
    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS persona")
        onCreate(db)
    }
}
```

#### Insertar, consultar, actualizar, eliminar

```kotlin
val db = dbHelper.writableDatabase

// INSERT
val values = ContentValues().apply {
    put("nombre", "Ana")
    put("edad", 25)
}
val id = db.insert("persona", null, values)

// SELECT parametrizado
val cursor = db.readableDatabase.rawQuery(
    "SELECT id, nombre, edad FROM persona WHERE edad >= ?",
    arrayOf("18")
)
cursor.use {
    while (it.moveToNext()) {
        val nombre = it.getString(it.getColumnIndexOrThrow("nombre"))
        println(nombre)
    }
}

// UPDATE
val upd = ContentValues().apply { put("edad", 26) }
db.update("persona", upd, "id = ?", arrayOf(id.toString()))

// DELETE
db.delete("persona", "id = ?", arrayOf(id.toString()))
```

### 12.6 Room (recomendado en Android moderno)

Room proporciona verificación en compilación, menos boilerplate e integración con Flow/corrutinas.

```kotlin
@Entity(tableName = "persona")
data class PersonaEntity(
    @PrimaryKey(autoGenerate = true) val id: Int = 0,
    val nombre: String,
    val edad: Int
)

@Dao
interface PersonaDao {
    @Query("SELECT * FROM persona WHERE edad >= :minEdad")
    suspend fun mayores(minEdad: Int): List<PersonaEntity>

    @Insert suspend fun insertar(p: PersonaEntity): Long
    @Update suspend fun actualizar(p: PersonaEntity)
    @Delete suspend fun eliminar(p: PersonaEntity)
}

@Database(entities = [PersonaEntity::class], version = 1)
abstract class AppDb : RoomDatabase() {
    abstract fun personaDao(): PersonaDao
}
```

### 12.7 Transacciones y buenas prácticas SQLite/Room

- Usa transacciones para operaciones múltiples relacionadas (`db.beginTransaction()` / `@Transaction` en Room).
- Cierra cursores (`use`) o deja que Room gestione recursos.
- Parametriza consultas; nunca concatenes entrada de usuario en SQL.
- Ejecuta BD fuera del hilo principal (`Dispatchers.IO`, `suspend`, Room).
- Define migraciones al cambiar versión de esquema; evita `fallbackToDestructiveMigration` en producción salvo decisión consciente.

### 12.8 SQL Server: patrón recomendado (API intermedia)

```text
App Android (Kotlin) -> Retrofit/HTTP -> API Backend (.NET/Node/etc.) -> SQL Server
```

Ventajas: credenciales protegidas, reglas centralizadas, escalabilidad, auditoría. Es el patrón recomendado para producción móvil.

### 12.9 SQL Server por JDBC (Kotlin/JVM, no recomendado en Android)

```kotlin
val url = "jdbc:sqlserver://SERVIDOR:1433;databaseName=MiBD;encrypt=true;trustServerCertificate=true"
val user = System.getenv("DB_USER") ?: ""
val password = System.getenv("DB_PASSWORD") ?: ""

DriverManager.getConnection(url, user, password).use { conn ->
    conn.prepareStatement("SELECT id, nombre FROM persona WHERE edad >= ?").use { stmt ->
        stmt.setInt(1, 18)
        stmt.executeQuery().use { rs ->
            while (rs.next()) {
                println("${rs.getInt("id")} - ${rs.getString("nombre")}")
            }
        }
    }
}
```

> Usar solo en contexto JVM controlado (escritorio/servidor/lab). En Android, usar API.

### 12.10 Checklist de persistencia

- [ ] Estrategia elegida según contexto (local/remoto, Android/JVM).
- [ ] Datos sensibles no hardcodeados; credenciales fuera del código.
- [ ] Consultas parametrizadas y manejo de errores.
- [ ] Operaciones de BD/IO fuera del hilo principal.
- [ ] Migraciones/versión de esquema definidas.
- [ ] Validación al cargar y antes de guardar.
- [ ] Backup/exportación cuando los datos son críticos.

---
## 13. Permisos, GPS y buenas prácticas

### 13.1 Permisos en Android

Los permisos sensibles se declaran en el `AndroidManifest.xml` y, desde Android 6.0+, muchos se solicitan en tiempo de ejecución.

```xml
<uses-permission android:name="android.permission.INTERNET" />
<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />
```

### 13.2 Solicitar permiso en tiempo de ejecución

```kotlin
val permiso = Manifest.permission.ACCESS_FINE_LOCATION
if (ContextCompat.checkSelfPermission(this, permiso) != PackageManager.PERMISSION_GRANTED) {
    ActivityCompat.requestPermissions(this, arrayOf(permiso), 100)
}
```

### 13.3 GPS / ubicación (patrón general)

- Verificar permisos.
- Obtener proveedor de ubicación (`FusedLocationProviderClient` recomendado).
- Manejar casos sin permiso, GPS apagado o ubicación nula.

```kotlin
val fusedLocationClient = LocationServices.getFusedLocationProviderClient(this)
fusedLocationClient.lastLocation.addOnSuccessListener { location ->
    if (location != null) {
        val lat = location.latitude
        val lon = location.longitude
        Toast.makeText(this, "Lat: $lat, Lon: $lon", Toast.LENGTH_SHORT).show()
    }
}
```

### 13.4 Errores comunes en TNT

| Problema | Causa típica | Solución |
|---|---|---|
| `NullPointerException` | Uso de `!!`, vista no encontrada, dato nulo | Validar nulos, revisar IDs, usar `?.` y `?:` |
| La app se cierra al parsear número | `toInt()` sobre texto vacío/inválido | Usar `toIntOrNull()` y validar |
| No conecta a API | IP/puerto incorrectos, sin Internet, HTTP claro | Revisar URL, permisos, `cleartext`, backend activo |
| Llamada de red falla en Android | Operación en hilo principal o error no manejado | Usar corrutinas y `try/catch` |
| Datos no persisten | Se guardan solo en memoria | Usar SQLite/Room o backend |
| `findViewById` devuelve null | ID incorrecto o layout no cargado | Revisar `setContentView` y IDs del XML |

### 13.5 Buenas prácticas

- Validar entradas antes de procesar o enviar.
- No bloquear el hilo principal con red o BD.
- Manejar errores con mensajes útiles al usuario.
- Usar nombres claros para variables, IDs y clases.
- Separar responsabilidades cuando el proyecto crezca: UI, modelos, red, datos.
- No exponer credenciales de base de datos en apps Android.
- Usar `val` por defecto y mantener null safety.

---

## 14. Chuleta rápida

### Sintaxis esencial

```kotlin
// Variables
val fijo = 10
var variable = 20

// Null safety
val nombre: String? = null
val largo = nombre?.length ?: 0

// Función
fun suma(a: Int, b: Int) = a + b

// Data class
data class Persona(val id: Int, val nombre: String)

// When
val tipo = when (variable) {
    0 -> "cero"
    in 1..10 -> "rango"
    else -> "otro"
}
```

### Android esencial

```kotlin
// Referenciar vista
val btn = findViewById<Button>(R.id.btnAccion)

// Evento
btn.setOnClickListener {
    Toast.makeText(this, "Hola", Toast.LENGTH_SHORT).show()
}

// Navegar
startActivity(Intent(this, OtraActivity::class.java))
```

### Retrofit esencial

```kotlin
interface Api {
    @GET("ListadoPersonas")
    suspend fun listado(): Response<Datos>
}

lifecycleScope.launch {
    try {
        val res = RetrofitCliente.ruta.ListadoPersonas()
        if (res.isSuccessful) { /* usar res.body() */ }
    } catch (e: Exception) { /* manejar error */ }
}
```

### SQLite esencial

```kotlin
val values = ContentValues().apply {
    put("nombre", "Ana")
    put("edad", 25)
}
db.insert("persona", null, values)
```

### Checklist antes de entregar

- [ ] Compila sin errores.
- [ ] IDs del XML coinciden con `findViewById` / binding.
- [ ] Validación de entradas vacías o inválidas.
- [ ] Permisos declarados y solicitados si aplica.
- [ ] Llamadas de red/BD fuera del hilo principal.
- [ ] Manejo de errores de red y respuestas HTTP.
- [ ] Sin credenciales sensibles hardcodeadas en la app.

---

*Manual regenerado a partir de los materiales TNT de la fuente indicada, usando el manual existente como referencia de cobertura. Para profundizar, revisar los proyectos y resúmenes dentro de la carpeta fuente.*


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Kotlin / Android / Persistencia](./img/infografia_sintesis_analitica_kotlin.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Ampliación didáctica y completa de persistencia: archivos, SharedPreferences/DataStore, JSON, SQLite, Room, transacciones, SQL Server vía API/JDBC, checklist. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`.
- Mantener este manual actualizado cuando cambien los materiales fuente o los procedimientos técnicos.
- Preservar la trazabilidad de rutas, ejemplos y referencias del área correspondiente.
