// Ejemplo didáctico: Persistencia con EF Core en ASP.NET MVC
// NuGet: Microsoft.EntityFrameworkCore.SqlServer (o Sqlite) + Tools

using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using System.ComponentModel.DataAnnotations;

// --- Modelo / Entidad ---
public class Producto
{
    public int Id { get; set; }

    [Required, StringLength(80)]
    public string Nombre { get; set; } = "";

    [Range(0, 999999)]
    public decimal Precio { get; set; }
}

// --- DbContext ---
public class AppDbContext : DbContext
{
    public AppDbContext(DbContextOptions<AppDbContext> options) : base(options) { }
    public DbSet<Producto> Productos => Set<Producto>();
}

// --- Program.cs (extracto) ---
// builder.Services.AddDbContext<AppDbContext>(opt =>
//     opt.UseSqlServer(builder.Configuration.GetConnectionString("Default")));

// --- Controller MVC con persistencia ---
public class ProductosController : Controller
{
    private readonly AppDbContext _db;
    public ProductosController(AppDbContext db) => _db = db;

    // READ
    public async Task<IActionResult> Index()
        => View(await _db.Productos.AsNoTracking().ToListAsync());

    // CREATE
    [HttpGet]
    public IActionResult Crear() => View(new Producto());

    [HttpPost, ValidateAntiForgeryToken]
    public async Task<IActionResult> Crear(Producto p)
    {
        if (!ModelState.IsValid) return View(p);
        _db.Productos.Add(p);
        await _db.SaveChangesAsync(); // persiste en BD
        TempData["ok"] = "Producto creado";
        return RedirectToAction(nameof(Index)); // PRG
    }

    // UPDATE
    [HttpGet]
    public async Task<IActionResult> Editar(int id)
    {
        var p = await _db.Productos.FindAsync(id);
        return p == null ? NotFound() : View(p);
    }

    [HttpPost, ValidateAntiForgeryToken]
    public async Task<IActionResult> Editar(Producto p)
    {
        if (!ModelState.IsValid) return View(p);
        _db.Update(p);
        await _db.SaveChangesAsync();
        return RedirectToAction(nameof(Index));
    }

    // DELETE
    [HttpPost, ValidateAntiForgeryToken]
    public async Task<IActionResult> Eliminar(int id)
    {
        var p = await _db.Productos.FindAsync(id);
        if (p != null) { _db.Productos.Remove(p); await _db.SaveChangesAsync(); }
        return RedirectToAction(nameof(Index));
    }
}