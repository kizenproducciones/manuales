# Manual C# — Síntesis Didáctica y Práctica

Manual de referencia para aprender C# desde fundamentos de consola hasta programación orientada a objetos, colecciones, persistencia y nociones de acceso a datos.

## Metadatos

| Campo | Valor |
|---|---|
| **Versión** | 1.2 |
| **Fecha** | 2026-12-03 |
| **Estado** | Vigente |
| **Origen de datos** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
| **Fuentes específicas** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Programacion_CSharp`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Programacion_Orientada_a_Objetos` |

> **Material adicional detectado en `02_SEMESTRES`:** carpetas `backend_csharp` en Semestre 4 (APIs ASP.NET/.NET) — útil como ruta de extensión, no como base principal de este manual.

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes y desarrolladores en formación que inician o refuerzan conocimientos de C# y POO. |
| **Alcance** | Entorno C#, sintaxis, tipos, control de flujo, métodos, clases, encapsulación, colecciones, persistencia, SQL/SQLite, EF Core y nociones de WinForms, según el contenido disponible en el manual. |
| **Prerrequisitos** | Conocimientos básicos de lógica de programación y manejo de entorno de desarrollo .NET. |
| **Cómo usar este manual** | Seguir el índice por secciones según necesidad; usar los ejemplos como referencia y validar el comportamiento en un proyecto C#. |

## Índice

1. [Cómo usar este manual](#1-cómo-usar-este-manual)
2. [Entorno y estructura de un proyecto C#](#2-entorno-y-estructura-de-un-proyecto-c)
3. [Sintaxis básica](#3-sintaxis-básica)
4. [Tipos, variables y conversión](#4-tipos-variables-y-conversión)
5. [Operadores y control de flujo](#5-operadores-y-control-de-flujo)
6. [Métodos y organización del código](#6-métodos-y-organización-del-código)
7. [Clases, objetos y constructores](#7-clases-objetos-y-constructores)
8. [Encapsulación, propiedades y validación](#8-encapsulación-propiedades-y-validación)
9. [ToString, override y representación de objetos](#9-tostring-override-y-representación-de-objetos)
10. [Colecciones y LINQ](#10-colecciones-y-linq)
11. [Persistencia de datos en C#](#11-persistencia-de-datos-en-c)
12. [Control de cambios](#control-de-cambios)

---

## 1. Cómo usar este manual

| Si necesitas... | Ve a... |
|---|---|
| Empezar desde cero en C# | Secciones 2–6 |
| Entender clases y objetos | Secciones 7–9 |
| Trabajar con listas y búsquedas | Sección 10 |
| Guardar/leer datos en CSV | Sección 11 |

---

## 2. Entorno y estructura de un proyecto C#

![Flujo de C# en .NET: del código a la ejecución](./img/flujo_dotnet.svg)

*Cómo leer el diagrama: sigue el camino desde el archivo `.cs` hasta la ejecución en el runtime de .NET. Distingue errores de compilación de errores de ejecución.*

- **Para qué sirve:** entender dónde se compila y dónde se ejecuta un programa C#.
- **Cuándo usarlo:** al crear proyectos, compilar con `dotnet build` o ejecutar con `dotnet run`.
- **Error común:** confundir un error de compilación (no genera assembly) con una excepción en runtime.

### 2.1 Archivos comunes

| Archivo/carpeta | Propósito |
|---|---|
| `.sln` | Solución; agrupa proyectos |
| `.csproj` | Configuración del proyecto |
| `Program.cs` | Punto de entrada típico |
| `*.cs` | Clases y lógica |
| `App.config` | Configuración en proyectos .NET Framework |
| `bin/`, `obj/` | Salidas de compilación (generadas) |

### 2.2 Punto de entrada

```csharp
using System;

class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine("Hola C#");
    }
}
```

- `Main` es el método donde inicia la ejecución.
- `static` permite ejecutarlo sin crear una instancia de `Program`.
- `Console.WriteLine` imprime en consola.

### 2.3 Namespaces y using

```csharp
using System;
using System.Collections.Generic;
using System.Linq;

namespace ConsolaTest
{
    internal class Persona { }
}
```

- `using` importa namespaces.
- `namespace` organiza tipos y evita colisiones de nombres.

---

## 3. Sintaxis básica

### 3.1 Estructura de una instrucción

```csharp
int edad = 30;
Console.WriteLine(edad);
```

- Las instrucciones terminan con `;`.
- Los bloques se delimitan con `{ }`.
- C# es sensible a mayúsculas/minúsculas (`edad` != `Edad`).

### 3.2 Comentarios

```csharp
// Comentario de una línea

/* Comentario
   de varias líneas */
```

### 3.3 Salida y entrada por consola

```csharp
Console.Write("Ingrese su nombre: ");
string nombre = Console.ReadLine();

Console.WriteLine($"Hola, {nombre}");
```

`Console.ReadLine()` devuelve `string` (o `null` en algunos contextos); valida antes de convertir.

---

## 4. Tipos, variables y conversión

### 4.1 Tipos comunes

| Tipo | Ejemplo | Uso |
|---|---|---|
| `int` | `10` | Enteros |
| `double` | `1.75` | Decimales |
| `bool` | `true` | Verdadero/falso |
| `string` | `"Ana"` | Texto |
| `char` | `'A'` | Carácter |
| `List<T>` | `List<int>` | Colección dinámica |

### 4.2 Declaración

```csharp
int id = 1;
string nombre = "Carlos";
double peso = 75.5;
bool activo = true;
```

### 4.3 Conversión

```csharp
int edad = int.Parse("30");
double estatura = Convert.ToDouble("1.75");

if (int.TryParse(input, out int valor))
{
    Console.WriteLine(valor);
}
```

**Recomendación:** usa `TryParse` para entrada de usuario; evita caídas por formato inválido.

### 4.4 Null y strings

```csharp
if (string.IsNullOrWhiteSpace(nombre))
{
    Console.WriteLine("Nombre inválido");
}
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

### 5.2 Condicionales

```csharp
if (imc < 18.5)
{
    Console.WriteLine("Bajo peso");
}
else if (imc < 24.9)
{
    Console.WriteLine("Peso normal");
}
else
{
    Console.WriteLine("Sobrepeso u obesidad");
}
```

### 5.3 Bucles

```csharp
for (int i = 0; i < 5; i++)
{
    Console.WriteLine(i);
}

while (true)
{
    string input = Console.ReadLine();
    if (input == "0") break;
}

foreach (var persona in personas)
{
    Console.WriteLine(persona);
}
```

- `for`: cuando conoces iteraciones/índice.
- `while`: cuando depende de condición.
- `foreach`: para recorrer colecciones de forma legible.

---

## 6. Métodos y organización del código

### 6.1 Método básico

```csharp
public static int LeeEntero(string mensaje)
{
    Console.WriteLine(mensaje);
    while (true)
    {
        var input = Console.ReadLine();
        if (string.IsNullOrEmpty(input))
        {
            Console.WriteLine("La entrada no puede estar vacía.");
            continue;
        }
        if (int.TryParse(input, out int valor))
            return valor;

        Console.WriteLine("Entrada inválida.");
    }
}
```

### 6.2 Buenas prácticas

- Nombre descriptivo: verbo + intención (`ActualizarEdad`, `LeeEntero`).
- Método pequeño y con responsabilidad clara.
- Validar parámetros/entradas.
- Reutilizar métodos en lugar de duplicar lógica.

### 6.3 `static` vs instancia

- **Instancia:** opera sobre un objeto (`persona.CalcularIMC()`).
- **Static:** pertenece a la clase, no requiere objeto (`Persona.LeeEntero(...)`).

Usa `static` para utilidades generales; usa instancia para comportamiento ligado al estado del objeto.

---

## 7. Clases, objetos y constructores

![POO en C#: clase, objeto y encapsulación](./img/poo_clase_objeto.svg)

*Cómo leer el diagrama: la clase es el molde; `new` crea objetos con estado propio; las propiedades/validación protegen el estado interno.*

- **Para qué sirve:** visualizar la relación entre clase, instancias y encapsulación.
- **Cuándo usarlo:** al modelar entidades del dominio y definir reglas de validación.
- **Error común:** exponer campos públicos mutables o dejar objetos en estado inválido.

### 7.1 Clase y objeto

Una **clase** define estructura y comportamiento; un **objeto** es una instancia concreta.

```csharp
internal class Individuo
{
    private int id;
    private string nombre;
    private int edad;
    private double peso;
    private double estatura;

    public Individuo(int id, string nombre, int edad, double peso, double estatura)
    {
        this.Id = id; // usa propiedad para aplicar validación
        this.Nombre = nombre;
        this.Edad = edad;
        this.Peso = peso;
        this.Estatura = estatura;
    }
}
```

### 7.2 Instanciación

```csharp
Individuo juan = new Individuo(1, "Juan", 30, 75.5, 1.70);
```

### 7.3 `this`

`this` referencia la instancia actual. Ayuda a distinguir campos/parámetros y a hacer explícito el estado del objeto.

---

## 8. Encapsulación, propiedades y validación

### 8.1 Encapsulación

Consiste en proteger el estado interno y exponer acceso controlado.

```csharp
private int id;

public int Id
{
    get => id;
    set
    {
        if (value > 0)
            id = value;
        else
        {
            id = 1000;
            Console.WriteLine("El ID no puede ser negativo o 0.");
        }
    }
}
```

### 8.2 Auto-propiedades

```csharp
public int Id { get; set; }
public string Nombre { get; set; }
public bool Completada { get; set; }
```

Útiles cuando no necesitas lógica adicional en `get/set`.

### 8.3 Regla práctica

- Usa **campos privados + propiedades** cuando haya validación o reglas.
- Usa **auto-propiedades** para modelos simples/DTOs.
- Evita exponer campos públicos mutables sin control.

---

## 9. ToString, override y representación de objetos

### 9.1 `ToString()`

```csharp
public override string ToString()
{
    return $"ID: {Id}, Nombre: {Nombre}, Edad: {Edad} Años";
}
```

- `override` reemplaza el comportamiento heredado de `object`.
- Útil para depurar, mostrar en consola o logs.

### 9.2 Representación para CSV

```csharp
public string ToCsvString()
{
    return $"{this.id},{this.nombre},{this.edad}";
}
```

Separar `ToString()` (humano) de `ToCsvString()` (formato de persistencia) evita mezclar propósitos.

---

## 10. Colecciones y LINQ

![Pipeline de colecciones y LINQ en C#](./img/linq_pipeline.svg)

*Cómo leer el diagrama: la colección entra al pipeline, se filtra/proyecta/ordena y al final se materializa con `ToList()` o se obtiene un elemento.*

- **Para qué sirve:** consultar colecciones de forma declarativa y legible.
- **Cuándo usarlo:** para filtrar, buscar, validar existencia o transformar datos en memoria.
- **Error común:** olvidar `using System.Linq;` o no manejar `null` tras `FirstOrDefault()`.

### 10.1 Listas

```csharp
List<Individuo> alumnos = new List<Individuo>();
alumnos.Add(new Individuo(1, "Juan", 30, 75.5, 1.70));
```

### 10.2 Recorrer

```csharp
foreach (Individuo alumno in alumnos)
{
    Console.WriteLine(alumno);
}
```

### 10.3 Búsqueda con LINQ

```csharp
using System.Linq;

Individuo? encontrado = alumnos.FirstOrDefault(a => a.Id == idBuscado);

if (encontrado != null)
    Console.WriteLine(encontrado);
else
    Console.WriteLine("No existe");
```

### 10.4 Métodos LINQ útiles

| Método | Uso |
|---|---|
| `FirstOrDefault()` | Primer elemento o `null`/default |
| `Any()` | Verifica si existe algún elemento que cumpla condición |
| `Where()` | Filtra elementos |
| `Select()` | Proyecta/transforma |
| `ToList()` | Materializa resultado |

Ejemplo:

```csharp
bool existe = lista.Any(p => p.Id == idNuevo);
```

---

## 11. Persistencia de datos en C#

![Infografía: persistencia en C#](./img/infografia_persistencia_csharp.svg)

*Infografía didáctica: opciones de persistencia en C# y buenas prácticas.*

La **persistencia** es la capacidad de conservar datos más allá de la ejecución del programa. Sin persistencia, los objetos en memoria se pierden al cerrar la aplicación.

### 11.1 Mapa mental de persistencia

| Tipo | Formato/tecnología | Ideal para | Ejemplo |
|---|---|---|---|
| Archivo de texto | `.txt`, `.log` | Texto simple, logs | Notas, trazas |
| Archivo estructurado | `.csv` | Tablas simples, intercambio | Exportar personas |
| Archivo de objetos | `.json` | Objetos/configuración | Guardar lista de tareas |
| Base de datos local | SQLite | Datos estructurados, CRUD, consultas | App de tareas |
| Base de datos/ORM | SQL Server + EF Core | Aplicaciones empresariales | Sistema con relaciones |

### 11.2 Conceptos clave

- **Serializar:** convertir un objeto en memoria a un formato almacenable (JSON, CSV, bytes, filas SQL).
- **Deserializar:** reconstruir el objeto desde el formato almacenado.
- **Encoding:** forma de representar caracteres; usa `UTF8` para evitar problemas con acentos.
- **Recurso:** archivo, conexión o stream que debe cerrarse/liberarse; en C# usa `using`.
- **Integridad:** que los datos se guarden completos y válidos; en BD se apoya en constraints y transacciones.

### 11.3 Archivos y streams

C# ofrece dos estilos comunes:

| API | Cuándo usarla | Ejemplo |
|---|---|---|
| `File.*` | Operaciones simples de archivo completo | `File.WriteAllText`, `File.ReadAllText` |
| `StreamWriter/StreamReader` | Escritura/lectura controlada, línea a línea o grandes volúmenes | CSV, logs, procesamiento progresivo |

```csharp
using System.IO;
using System.Text;

// Escritura simple
File.WriteAllText("nota.txt", "Hola persistencia", Encoding.UTF8);

// Lectura simple
string contenido = File.ReadAllText("nota.txt", Encoding.UTF8);

// Verificar existencia
if (File.Exists("nota.txt"))
{
    Console.WriteLine("El archivo existe");
}
```

**Regla:** para archivos pequeños, `File.*` es cómodo; para flujos o escritura incremental, `StreamWriter/StreamReader`.

### 11.4 CSV: persistencia tabular simple

CSV (Comma-Separated Values) guarda datos como filas y columnas. Es útil para exportar/importar, pero requiere cuidado con comas, saltos de línea y tipos.

#### Grabar CSV

```csharp
using System.IO;
using System.Text;

public static void GrabarPersonasCSV(string ruta, List<Persona> personas)
{
    using var sw = new StreamWriter(ruta, false, Encoding.UTF8);
    sw.WriteLine("Id,Nombre,Edad"); // encabezado

    foreach (Persona p in personas)
    {
        // Ideal: método dedicado para evitar mezclar formato con UI
        sw.WriteLine(p.ToCsvString()); // ej: "1,Ana,25"
    }
}
```

#### Leer CSV

```csharp
public static List<Persona> LeerPersonasCSV(string ruta)
{
    var resultado = new List<Persona>();
    if (!File.Exists(ruta)) return resultado;

    var lineas = File.ReadAllLines(ruta, Encoding.UTF8);
    for (int i = 1; i < lineas.Length; i++) // saltar encabezado
    {
        var partes = lineas[i].Split(',');
        if (partes.Length != 3) continue;

        if (int.TryParse(partes[0], out int id) &&
            int.TryParse(partes[2], out int edad))
        {
            resultado.Add(new Persona { Id = id, Nombre = partes[1].Trim(), Edad = edad });
        }
    }
    return resultado;
}
```

#### Cuándo usar CSV

- **Sí:** datos simples, reportes, intercambio con Excel/herramientas.
- **No tanto:** objetos anidados, relaciones complejas, consultas avanzadas o alta concurrencia.

### 11.5 JSON: persistencia de objetos

JSON es el formato más práctico para guardar objetos, listas y configuraciones. En C# moderno se usa `System.Text.Json`.

#### Modelo

```csharp
internal class Persona
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int Edad { get; set; }
}
```

#### Guardar (serializar)

```csharp
using System.Text.Json;
using System.IO;
using System.Text;

var opciones = new JsonSerializerOptions
{
    WriteIndented = true // legible para humanos
};

string json = JsonSerializer.Serialize(listaPersonas, opciones);
File.WriteAllText("personas.json", json, Encoding.UTF8);
```

#### Cargar (deserializar)

```csharp
List<Persona> personas = new();

if (File.Exists("personas.json"))
{
    string json = File.ReadAllText("personas.json", Encoding.UTF8);
    personas = JsonSerializer.Deserialize<List<Persona>>(json) ?? new List<Persona>();
}
```

#### Buenas prácticas JSON

- Usar `WriteIndented = true` en desarrollo; en producción puede omitirse.
- Manejar `null` tras deserializar.
- Controlar errores con `try/catch` para JSON corrupto.
- Validar datos cargados antes de usarlos (IDs, rangos, campos requeridos).
- Para propiedades con nombres diferentes, usar `[JsonPropertyName("...")]`.

```csharp
try
{
    var personas = JsonSerializer.Deserialize<List<Persona>>(json);
}
catch (JsonException ex)
{
    Console.WriteLine($"JSON inválido: {ex.Message}");
}
```

### 11.6 Persistencia en base de datos (SQL)

Cuando los datos crecen o requieren consultas, relaciones e integridad, conviene usar una base de datos.

| Necesidad | Archivo/JSON | Base de datos |
|---|---|---|
| Guardar configuración simple | Muy bien | Excesivo |
| Buscar por criterio | Manual/lento | SQL optimizado |
| Muchos registros | Limitado | Adecuado |
| Integridad referencial | Manual | Constraints/FK |
| Concurrencia/multiusuario | Complejo | Diseñado para ello |
| Transacciones | Difícil | Nativo |

En C#, el camino didáctico es:

1. **ADO.NET + SQL**: entiendes conexión, comandos, parámetros, readers. Ver [Sección 14](#14-sql-con-c-adonet--sqlite).
2. **EF Core**: mapeas objetos a tablas con menos código SQL manual. Ver [Sección 15](#15-entity-framework-core-introducción).

### 11.7 Manejo de errores en persistencia

La persistencia falla por causas reales: archivo bloqueado, ruta inválida, disco lleno, permisos, JSON mal formado, BD no disponible.

```csharp
try
{
    File.WriteAllText(ruta, json, Encoding.UTF8);
}
catch (UnauthorizedAccessException)
{
    Console.WriteLine("No hay permisos para escribir el archivo.");
}
catch (DirectoryNotFoundException)
{
    Console.WriteLine("La carpeta no existe.");
}
catch (IOException ex)
{
    Console.WriteLine($"Error de E/S: {ex.Message}");
}
```

### 11.8 Buenas prácticas de persistencia

- **Separar responsabilidades:** no mezclar UI, lógica y acceso a datos en un mismo método.
- **Usar `using`:** libera streams, readers y conexiones.
- **Encoding explícito:** preferir `Encoding.UTF8`.
- **Validar antes de guardar y después de cargar.**
- **No confiar en la entrada:** al leer CSV/JSON/BD, valida tipos y nulls.
- **Evitar rutas frágiles:** considera rutas relativas configurables o directorios de datos.
- **Hacer backups/versionado** cuando los datos sean importantes.
- **Elegir el formato adecuado:** CSV para simple, JSON para objetos, SQL para consultas/integridad.

### 11.9 Persistencia en archivos de texto y binarios

#### Texto plano

```csharp
using System.Text;

// Append para logs
File.AppendAllText("app.log", $"[{DateTime.Now:O}] Inicio\n", Encoding.UTF8);

// Leer líneas
if (File.Exists("app.log"))
{
    foreach (string linea in File.ReadLines("app.log", Encoding.UTF8))
        Console.WriteLine(linea);
}
```

#### Binario

Para datos binarios (imágenes, buffers, formatos propios) usa `FileStream`/`BinaryWriter`/`BinaryReader`. Para objetos, **evita `BinaryFormatter`** (obsoleto/inseguro); prefiere JSON, protobuf u otro formato explícito.

```csharp
using var fs = new FileStream("datos.bin", FileMode.Create, FileAccess.Write);
using var bw = new BinaryWriter(fs, Encoding.UTF8);
bw.Write(42);
bw.Write("hola");
```

### 11.10 Rutas, directorios y buenas prácticas de archivos

```csharp
string baseDir = AppContext.BaseDirectory;
string datosDir = Path.Combine(baseDir, "datos");
Directory.CreateDirectory(datosDir); // idempotente

string ruta = Path.Combine(datosDir, "personas.json");
string temp = ruta + ".tmp";

// Escritura atómica simple: escribir temp y luego reemplazar
File.WriteAllText(temp, json, Encoding.UTF8);
File.Move(temp, ruta, overwrite: true);
```

- Usa `Path.Combine` en vez de concatenar `\` o `/`.
- No hardcodees rutas absolutas de máquina.
- Para datos de usuario, considera `Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData)`.

### 11.11 SQLite con ADO.NET (persistencia relacional ligera)

SQLite es ideal para aprender SQL y persistencia local sin servidor. Paquete típico: `Microsoft.Data.Sqlite`.

```csharp
using Microsoft.Data.Sqlite;

string cs = "Data Source=app.db";
using var con = new SqliteConnection(cs);
con.Open();

var create = con.CreateCommand();
create.CommandText = @"
CREATE TABLE IF NOT EXISTS persona (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  nombre TEXT NOT NULL,
  edad INTEGER NOT NULL
);";
create.ExecuteNonQuery();

// INSERT parametrizado
var insert = con.CreateCommand();
insert.CommandText = "INSERT INTO persona(nombre, edad) VALUES ($nombre, $edad)";
insert.Parameters.AddWithValue("$nombre", "Ana");
insert.Parameters.AddWithValue("$edad", 25);
insert.ExecuteNonQuery();

// SELECT
var select = con.CreateCommand();
select.CommandText = "SELECT id, nombre, edad FROM persona WHERE edad >= $min";
select.Parameters.AddWithValue("$min", 18);
using var reader = select.ExecuteReader();
while (reader.Read())
{
    Console.WriteLine($"{reader.GetInt32(0)} {reader.GetString(1)} {reader.GetInt32(2)}");
}
```

**Puntos clave:** siempre parametrizar, usar `using`, manejar `SqliteException`, y usar transacciones para varias operaciones relacionadas.

### 11.12 Entity Framework Core (visión práctica)

EF Core es un ORM: mapea clases C# a tablas. Reduce SQL manual, pero debes entender qué genera.

```csharp
public class AppDbContext : DbContext
{
    public DbSet<Persona> Personas => Set<Persona>();
    protected override void OnConfiguring(DbContextOptionsBuilder options)
        => options.UseSqlite("Data Source=app.db");
}

// Uso
using var db = new AppDbContext();
db.Database.EnsureCreated();
db.Personas.Add(new Persona { Nombre = "Ana", Edad = 25 });
db.SaveChanges();

var mayores = db.Personas.Where(p => p.Edad >= 18).ToList();
```

> **Aporte:** aprende primero ADO.NET/SQL para entender fundamentos; luego usa EF Core para productividad.

### 11.13 Patrón Repository/DAO (separación de responsabilidades)

```csharp
public interface IPersonaRepository
{
    void Agregar(Persona p);
    List<Persona> ObtenerTodas();
}

public class PersonaJsonRepository : IPersonaRepository
{
    private readonly string _ruta;
    public PersonaJsonRepository(string ruta) => _ruta = ruta;

    public List<Persona> ObtenerTodas() { /* leer JSON */ return new(); }
    public void Agregar(Persona p) { /* cargar, agregar, guardar */ }
}
```

Esto permite cambiar la implementación (JSON -> SQLite -> API) sin reescribir la UI/lógica.

### 11.14 Checklist de persistencia

- [ ] Formato elegido según necesidad (texto/CSV/JSON/SQLite/BD).
- [ ] Encoding UTF-8 explícito.
- [ ] `using`/dispose en streams y conexiones.
- [ ] Validación al cargar y antes de guardar.
- [ ] Manejo de excepciones (`IOException`, `JsonException`, `SqliteException`).
- [ ] Consultas parametrizadas (nunca concatenar SQL con entrada del usuario).
- [ ] Rutas portables con `Path.Combine`.
- [ ] Backup/versión para datos críticos.

### 11.15 ¿Qué persistencia elegir?

![Decisión de persistencia en C#](./img/persistencia_decision.svg)

*Cómo leer el diagrama: parte por la complejidad de los datos; si crecen las consultas, relaciones o concurrencia, pasa a SQLite/BD.*

| Escenario | Recomendación |
|---|---|
| Configuración simple | JSON |
| Log/traza | Texto append |
| Tabla simple/intercambio | CSV |
| Objetos/listas locales | JSON |
| CRUD local, consultas, integridad | SQLite |
| App empresarial, multiusuario, relaciones | SQL Server/PostgreSQL + EF Core/API |
| Datos sensibles | Cifrado en reposo, secretos fuera del código |

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: C# y Persistencia](./img/infografia_sintesis_analitica_csharp.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.2 | 2026-12-03 | Mejora didáctica visual: se agregaron diagramas SVG (flujo .NET, POO clase/objeto/encapsulación, pipeline LINQ, decisión de persistencia), bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.1 | 2026-12-03 | Ampliación didáctica y completa de persistencia: texto/binario, rutas, escritura atómica, SQLite ADO.NET, EF Core, Repository/DAO, checklist y criterios de selección. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
- **Fuentes específicas:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Programacion_CSharp`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Programacion_Orientada_a_Objetos`.
- Al actualizar este manual, conservar la trazabilidad de origen, registrar la versión/fecha en el control de cambios y mantener la coherencia entre índice, encabezados y contenido técnico.
