# Manual Web — Síntesis Didáctica y Práctica

Manual de referencia para comprender y construir aplicaciones web, desde la interfaz (HTML, CSS y JavaScript) hasta la lógica de servidor con patrón MVC en ASP.NET.

## Metadatos

| Campo | Valor |
|---|---|
| **Versión** | 1.1 |
| **Fecha** | 2026-12-03 |
| **Estado** | Vigente |
| **Origen de datos** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
| **Fuentes específicas** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Interfaz_y_Diseno_Web`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Programacion_Web` |

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes y desarrolladores en formación que necesitan una base práctica de desarrollo web. |
| **Alcance** | Fundamentos web, HTML5, CSS, JavaScript, HTTP, ASP.NET MVC, persistencia y CRUD con Razor. |
| **Prerrequisitos** | Conocimientos básicos de programación, manejo de archivos y uso de navegador/editor de código. |
| **Cómo usar este manual** | Consultar el índice para ubicar el tema, revisar los ejemplos y aplicar las buenas prácticas en proyectos propios. |

## Índice

1. [Fundamentos web](#1-fundamentos-web)
2. [HTML5: estructura y semántica](#2-html5-estructura-y-semántica)
3. [CSS: estilos, layout y responsive](#3-css-estilos-layout-y-responsive)
4. [JavaScript: DOM, eventos y formularios](#4-javascript-dom-eventos-y-formularios)
5. [HTTP, cliente-servidor y arquitectura web](#5-http-cliente-servidor-y-arquitectura-web)
6. [ASP.NET MVC: Modelo, Vista, Controlador](#6-aspnet-mvc-modelo-vista-controlador)
7. [Persistencia en aplicaciones web](#7-persistencia-en-aplicaciones-web)
8. [CRUD web con Razor](#8-crud-web-con-razor)
9. [Buenas prácticas](#9-buenas-prácticas)
10. [Ejemplos de apoyo](#10-ejemplos-de-apoyo)
11. [Chuleta rápida](#11-chuleta-rápida)
12. [Control de cambios](#control-de-cambios)

---

## 1. Fundamentos web

![Flujo básico de una aplicación web](./img/flujo_web.svg)

*Cómo leer el diagrama: el cliente hace una petición HTTP; el servidor procesa y devuelve una respuesta que el navegador renderiza.*

- **Para qué sirve:** entender la base cliente-servidor de la web.
- **Cuándo usarlo:** al iniciar en HTML/CSS/JS o backend web.
- **Error común:** confundir front-end, back-end y protocolo HTTP.

| Capa | Tecnología | Rol |
|---|---|---|
| Estructura | HTML | Contenido y semántica |
| Presentación | CSS | Diseño, layout, colores, responsive |
| Comportamiento | JavaScript | Interacción, validación, DOM |
| Servidor | C#/PHP/Node/etc. | Lógica, datos, seguridad, API |
| Datos | SQL/NoSQL/archivos | Persistencia |

### Flujo básico

```text
Navegador -> HTTP Request -> Servidor/Aplicación -> BD/Servicio
Navegador <- HTTP Response <- HTML/CSS/JS/JSON <- Resultado
```

---

## 2. HTML5: estructura y semántica

### 2.1 Estructura base

```html
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Mi página</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <header>...</header>
  <main>...</main>
  <footer>...</footer>
</body>
</html>
```

### 2.2 Etiquetas semánticas

| Etiqueta | Uso |
|---|---|
| `<header>` | Encabezado de página/sección |
| `<nav>` | Navegación |
| `<main>` | Contenido principal |
| `<section>` | Sección temática |
| `<article>` | Contenido independiente |
| `<aside>` | Contenido lateral |
| `<footer>` | Pie de página |
| `<h1>.. <h6>` | Jerarquía de títulos |
| `<p>` | Párrafo |
| `<ul>/<ol>/<li>` | Listas |
| `<a>` | Enlace |
| `<img>` | Imagen |
| `<form>` | Formulario |
| `<button>` | Botón |

### 2.3 Formularios

```html
<form action="/Home/Agregar" method="post">
  <label for="nombre">Nombre</label>
  <input id="nombre" name="nombre" type="text" required>

  <label for="email">Email</label>
  <input id="email" name="email" type="email">

  <button type="submit">Guardar</button>
</form>
```

**Regla**: usa `label for` + `id`, `name` para enviar datos, y validación HTML5 (`required`, `type`, `min`, `max`, `pattern`).

### 2.4 Buenas prácticas HTML

- Un solo `<h1>` principal por página (salvo casos justificados).
- Usar semántica antes que `<div>` genérico.
- `alt` en imágenes.
- No usar etiquetas obsoletas (`<marquee>`, `<center>`). En materiales antiguos pueden aparecer; reemplazarlas por CSS.

---

## 3. CSS: estilos, layout y responsive

### 3.1 Formas de aplicar CSS

| Forma | Ejemplo | Uso |
|---|---|---|
| Externo | `<link rel="stylesheet" href="...">` | Recomendado |
| Interno | `<style>...</style>` | Casos puntuales |
| Inline | `style="..."` | Evitar en general |

### 3.2 Selectores y box model

```css
/* Selector de clase */
.card { padding: 1rem; margin: 1rem; border: 1px solid #ddd; }

/* Box model */
* { box-sizing: border-box; }
```

Box model: `content + padding + border + margin`.

### 3.3 Variables CSS

```css
:root {
  --color-fondo: #f6f3e9;
  --color-primario: #2d375a;
}
body { background: var(--color-fondo); color: var(--color-primario); }
```

### 3.4 Flexbox

Ideal para alinear elementos en una dimensión (fila o columna).

```css
.contenedor {
  display: flex;
  gap: 1rem;
  justify-content: space-between;
  align-items: center;
}
```

### 3.5 Grid

Ideal para layouts bidimensionales (filas y columnas).

```css
.layout {
  display: grid;
  grid-template-columns: 250px 1fr 250px;
  grid-template-rows: auto 1fr auto;
  gap: 1rem;
}
```

### 3.6 Responsive

```css
html { font-size: 62.5%; } /* opcional: 1rem = 10px */
img { max-width: 100%; height: auto; }

@media (max-width: 768px) {
  .layout { grid-template-columns: 1fr; }
}
```

Reglas clave:

- `<meta name="viewport" ...>`
- Unidades relativas (`rem`, `%`, `vw/vh`) cuando convenga.
- Imágenes fluidas.
- Media queries por puntos de quiebre.

---

## 4. JavaScript: DOM, eventos y formularios

### 4.1 DOM y eventos

```html
<button id="btn">Saludar</button>
<p id="msg"></p>
<script>
  document.getElementById('btn').addEventListener('click', () => {
    document.getElementById('msg').textContent = 'Hola';
  });
</script>
```

### 4.2 Validación simple

```js
const form = document.querySelector('#form');
form.addEventListener('submit', (e) => {
  const nombre = document.querySelector('#nombre').value.trim();
  if (!nombre) {
    e.preventDefault();
    alert('Nombre requerido');
  }
});
```

### 4.3 Buenas prácticas JS

- Validar en cliente **y** en servidor.
- No confiar en datos del navegador.
- Usar `addEventListener` en vez de JS inline cuando sea posible.
- Manejar errores y estados vacíos.

---

## 5. HTTP, cliente-servidor y arquitectura web

### 5.1 HTTP

| Método | Uso típico |
|---|---|
| GET | Obtener/mostrar datos |
| POST | Enviar/crear datos |
| PUT/PATCH | Actualizar |
| DELETE | Eliminar |

### 5.2 Request/Response

```text
POST /Home/Nuevo HTTP/1.1
Content-Type: application/x-www-form-urlencoded

txtUsuarioNuevo=ana&txtContraseñaNuevo=123
```

Respuesta: HTML renderizado, redirect, JSON, error, etc.

### 5.3 Estado

HTTP es sin estado; el estado se maneja con sesión, cookies, tokens, BD.

> **Figura:** Ciclo de petición HTTP en una aplicación web.
>
> ```

---

## 6. ASP.NET MVC: Modelo, Vista, Controlador

![Patrón MVC en aplicaciones web](./img/mvc_web.svg)

*Cómo leer el diagrama: el controlador coordina; el modelo gestiona datos; la vista presenta la interfaz.*

- **Para qué sirve:** separar responsabilidades en aplicaciones web.
- **Cuándo usarlo:** al diseñar apps con ASP.NET MVC u otros frameworks MVC.
- **Error común:** poner lógica de negocio en la vista o acceso a datos directo en la UI.

> **Figura 4:** Arquitectura MVC (Modelo-Vista-Controlador) para aplicaciones web.
>
> ![Arquitectura MVC](ejemplos/mvcV2.jpg)

> **Diagrama complementario (legible):** Patrón MVC en ASP.NET.
>
> ```

El patrón MVC separa responsabilidades.

| Componente | Responsabilidad | Ejemplo |
|---|---|---|
| Model | Datos y reglas | `Datos.cs` |
| View | UI (Razor/HTML) | `Agregar.cshtml` |
| Controller | Recibe request, coordina, devuelve vista | `HomeController.cs` |

### 6.1 Modelo

```csharp
public class Datos
{
    public string? usuario_ { get; set; }
    public string? contrasena_ { get; set; }
    public string? habilitado_ { get; set; }
}
```

### 6.2 Controlador

```csharp
public class HomeController : Controller
{
    static List<Datos> listado = new();

    public IActionResult Agregar()
    {
        ViewBag.respuesta = listado;
        return View();
    }

    [HttpPost]
    public IActionResult Nuevo(Datos dto)
    {
        if (!ModelState.IsValid) return View("Agregar", dto);
        listado.Add(dto);
        return RedirectToAction("Agregar");
    }
}
```

### 6.3 Vista Razor

```cshtml
@model Datos
<form asp-action="Nuevo" method="post">
  <input asp-for="usuario_" />
  <input asp-for="contrasena_" type="password" />
  <button type="submit">Añadir</button>
</form>
```

### 6.4 Observaciones sobre patrones observados en materiales

En ejemplos de clase se ven patrones útiles para aprender (ViewBag, listas estáticas, formularios Razor). Para producción, mejorar:

- Evitar lista estática como "BD".
- Usar validación (`ModelState`, DataAnnotations).
- No exponer contraseñas en texto plano.
- Usar POST para crear/editar/eliminar.
- Proteger contra CSRF (Razor lo ayuda con tokens en formularios).

### 6.5 Ciclo MVC en ASP.NET

```text
Request HTTP
  -> Routing (selecciona Controller/Action)
  -> Model Binding (mapea form/query/route a parámetros/modelo)
  -> Validación (ModelState / DataAnnotations)
  -> Action del Controller
  -> Acceso a datos/servicios
  -> ActionResult (View, Redirect, Json, StatusCode)
  -> View Razor renderiza HTML
Response HTTP
```

### 6.6 Routing

```csharp
// Convencional
app.MapControllerRoute(
    name: "default",
    pattern: "{controller=Home}/{action=Index}/{id?}");
```

Ejemplos: `/Usuarios/Index`, `/Usuarios/Editar/5`.

### 6.7 ViewModel y validación

Usa **ViewModel/DTO** para separar la entidad de BD de lo que la vista necesita.

```csharp
public class UsuarioCreateVM
{
    [Required(ErrorMessage = "Nombre requerido")]
    public string Nombre { get; set; } = "";

    [Required, EmailAddress]
    public string Email { get; set; } = "";
}
```

En la vista: `asp-validation-for` y `asp-validation-summary`. En el controller: `if (!ModelState.IsValid) return View(vm);`

### 6.8 ActionResults comunes

| Resultado | Uso |
|---|---|
| `View()` | Renderiza HTML |
| `RedirectToAction()` | Post-Redirect-Get |
| `Json()` | Respuesta API/AJAX |
| `NotFound()` | 404 |
| `BadRequest()` | 400 |

> **PRG (Post/Redirect/Get)**: tras un POST exitoso, redirigir para evitar reenvío del formulario al refrescar.

---

## 7. Persistencia en aplicaciones web

La persistencia permite conservar datos más allá de una request o del cierre de la app. En web hay que distinguir **estado temporal** y **persistencia real**.

### 7.1 Tipos de estado/persistencia

| Mecanismo | Dónde vive | Duración | Uso típico | Cuidado |
|---|---|---|---|---|
| Variables en memoria | Proceso servidor | Mientras corre la app | Demo/prototipo | Se pierde al reiniciar; no escalar |
| Cookies | Navegador | Configurable | Preferencias, sesión/token | No guardar secretos; tamaño limitado |
| Session | Servidor (asociada a usuario) | Sesión de usuario | Carrito, login temporal | Expira; escalar con cuidado |
| TempData | Servidor (entre redirects) | 1 request aprox. | Mensajes flash | Corto plazo |
| Archivos | Disco/almacenamiento | Persistente | Logs, uploads, CSV/JSON | Concurrencia, permisos |
| Base de datos | SGBD | Persistente | Datos de negocio | Modelado, seguridad, backups |

### 7.2 Persistencia con base de datos en MVC

Flujo típico:

```text
Vista (form) -> Controller -> Modelo/Servicio/Repositorio -> BD -> Controller -> Vista
```

### 7.3 ADO.NET (control directo)

```csharp
using Microsoft.Data.SqlClient;

using var conn = new SqlConnection(connectionString);
using var cmd = new SqlCommand("SELECT Id, Nombre FROM Usuarios WHERE Id=@id", conn);
cmd.Parameters.AddWithValue("@id", id);
conn.Open();
using var reader = cmd.ExecuteReader();
```

- **Pros**: control, rendimiento, SQL explícito.
- **Contras**: más código repetitivo, mapeo manual.

### 7.4 EF Core (ORM recomendado en .NET moderno)

```csharp
public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }
    public DbSet<Usuario> Usuarios => Set<Usuario>();
}

// Program.cs
builder.Services.AddDbContext<AppDbContext>(opt =>
    opt.UseSqlServer(builder.Configuration.GetConnectionString("Default")));

// Controller
public class UsuariosController : Controller
{
    private readonly AppDbContext _db;
    public UsuariosController(AppDbContext db) => _db = db;

    public async Task<IActionResult> Index() =>
        View(await _db.Usuarios.ToListAsync());

    [HttpPost, ValidateAntiForgeryToken]
    public async Task<IActionResult> Crear(Usuario u)
    {
        if (!ModelState.IsValid) return View(u);
        _db.Usuarios.Add(u);
        await _db.SaveChangesAsync();
        return RedirectToAction(nameof(Index));
    }
}
```

### 7.5 Connection string y configuración

`appsettings.json`:

```json
{
  "ConnectionStrings": {
    "Default": "Server=localhost;Database=MiBD;Trusted_Connection=True;TrustServerCertificate=True"
  }
}
```

- No hardcodear credenciales en código.
- Usar secretos/variables de entorno en producción.
- Separar configuración por ambiente (Dev/Test/Prod).

### 7.6 Buenas prácticas de persistencia web

- Validar en servidor antes de persistir.
- Usar consultas parametrizadas / ORM.
- Manejar concurrencia y transacciones cuando corresponda.
- No guardar contraseñas en claro; usar hash.
- Usar migraciones/versionado de esquema (EF Migrations).
- Registrar errores y no exponer detalles sensibles al usuario.

---

## 8. CRUD web con Razor

### 8.1 Flujo CRUD

| Operación | HTTP | Acción típica | Vista |
|---|---|---|---|
| Create | GET/POST | `Agregar` / `Nuevo` | formulario |
| Read | GET | `Index` / `Detalle` | listado/detalle |
| Update | GET/POST | `Editar` / `EditarDatos` | formulario cargado |
| Delete | GET/POST | `Eliminar` / `ConfirmaEliminar` | confirmación |

### 8.2 Ejemplo de tabla Razor

```cshtml
@foreach (var u in ViewBag.respuesta)
{
  <tr>
    <td>@u.usuario_</td>
    <td>
      <form asp-action="Eliminar" method="post">
        <input type="hidden" name="id" value="@u.usuario_" />
        <button type="submit">Eliminar</button>
      </form>
    </td>
  </tr>
}
```

### 8.3 Validación y seguridad mínima

- Validar campos requeridos y formato.
- Usar parámetros tipados o modelos, no confiar en input crudo.
- Codificar salida (Razor ayuda por defecto).
- Evitar SQL concatenado (usar parámetros/EF).
- No guardar contraseñas en claro; usar hash.

---

## 9. Buenas prácticas

- **Semántica HTML**: mejora accesibilidad y mantenimiento.
- **CSS mantenible**: variables, clases claras, evitar inline.
- **Responsive primero**: viewport, flex/grid, imágenes fluidas.
- **Separación de responsabilidades**: MVC.
- **Validación doble**: cliente + servidor.
- **Seguridad**: CSRF, XSS, SQL Injection, manejo de secretos.
- **Accesibilidad**: labels, contraste, foco, teclado.
- **Rendimiento**: imágenes optimizadas, CSS/JS mínimos, caché.

---

## 10. Ejemplos de apoyo

Ver carpeta `ejemplos/`:

- `01_html_semantico.html` — estructura HTML5 semántica y formulario.
- `02_css_flex_grid.html` — layout responsive con Flexbox y Grid.
- `03_js_formulario.js` — validación DOM básica.
- `04_mvc_crud_patron.cs` — patrón didáctico MVC/CRUD (C#).
- `05_mvc_vista_razor.cshtml` — ejemplo de vista Razor.
- `06_persistencia_efcore_mvc.cs` — persistencia con EF Core en MVC (DbContext, CRUD, PRG).

---

## 11. Chuleta rápida

```text
HTML: estructura y semántica.
CSS: estilo, Flexbox/Grid, responsive.
JS: DOM, eventos, validación cliente.
HTTP: GET/POST, request/response, sin estado.
MVC: Model=datos, View=UI, Controller=coordinación; Routing -> Binding -> Action -> Result.
Persistencia: Session/Cookies/TempData para estado; BD + ADO.NET/EF Core para datos; validar y parametrizar.
CRUD: Create/Read/Update/Delete con validación, PRG y seguridad.
```

---


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Desarrollo Web](./img/infografia_sintesis_analitica_web.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica: diagramas SVG de flujo web y patrón MVC, bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`.
- **Fuentes específicas:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Interfaz_y_Diseno_Web`; `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Programacion_Web`.
- Al actualizar este manual, conservar la trazabilidad de origen, registrar la versión/fecha en el control de cambios y mantener la coherencia entre índice, encabezados y contenido técnico.
