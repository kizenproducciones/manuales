# Ejemplos de apoyo — C#

Ejemplos curados para acompañar `../Manual_CSharp.md`. Están pensados como referencia didáctica; algunos requieren adaptar namespaces, paquetes NuGet o cadena de conexión según el proyecto.

| Archivo | Tema | Qué muestra |
|---|---|---|
| `01_Fundamentos_Consola.cs` | Consola, tipos, conversión | `Main`, `ReadLine`, `TryParse`, formato |
| `02_Clase_Encapsulacion.cs` | POO base | Clase, constructor, propiedades, validación, `ToString` |
| `03_Listas_LINQ.cs` | Colecciones | `List<T>`, `foreach`, `FirstOrDefault`, `Any` |
| `04_Archivos_CSV.cs` | Persistencia simple | `StreamWriter/StreamReader`, CSV, `using`, UTF-8 |
| `05_SQLite_ADO_NET.cs` | SQL con C# | Conexión, `CREATE`, CRUD parametrizado, `Execute*`, `DataReader` |
| `06_EFCore_Modelo_Contexto.cs` | EF Core | Modelo, `DbContext`, `DbSet`, SQLite |
| `07_JSON_Persistencia.cs` | JSON | Serializar/deserializar objetos con `System.Text.Json` |

## Paquetes NuGet sugeridos

```bash
dotnet add package Microsoft.Data.Sqlite
dotnet add package Microsoft.EntityFrameworkCore.Sqlite
```