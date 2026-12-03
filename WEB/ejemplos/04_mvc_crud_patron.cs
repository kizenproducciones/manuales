// Ejemplo didáctico ASP.NET MVC (simplificado)
// Muestra el patrón Controller + Model + acciones CRUD.
// En producción: usar BD/EF, validación, autenticación, hash de contraseñas, antiforgery.

using Microsoft.AspNetCore.Mvc;
using System.ComponentModel.DataAnnotations;

namespace WebEjemplo.Models;

public class Usuario
{
    public int Id { get; set; }

    [Required, StringLength(50)]
    public string Nombre { get; set; } = string.Empty;

    [Required, EmailAddress]
    public string Email { get; set; } = string.Empty;
}

namespace WebEjemplo.Controllers;

public class UsuariosController : Controller
{
    // Demo en memoria; reemplazar por repositorio/BD.
    private static readonly List<Usuario> _db = new();
    private static int _nextId = 1;

    public IActionResult Index()
    {
        return View(_db);
    }

    [HttpGet]
    public IActionResult Crear() => View(new Usuario());

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Crear(Usuario model)
    {
        if (!ModelState.IsValid) return View(model);
        model.Id = _nextId++;
        _db.Add(model);
        return RedirectToAction(nameof(Index));
    }

    [HttpGet]
    public IActionResult Editar(int id)
    {
        var u = _db.FirstOrDefault(x => x.Id == id);
        if (u == null) return NotFound();
        return View(u);
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Editar(Usuario model)
    {
        if (!ModelState.IsValid) return View(model);
        var u = _db.FirstOrDefault(x => x.Id == model.Id);
        if (u == null) return NotFound();
        u.Nombre = model.Nombre;
        u.Email = model.Email;
        return RedirectToAction(nameof(Index));
    }

    [HttpPost]
    [ValidateAntiForgeryToken]
    public IActionResult Eliminar(int id)
    {
        var u = _db.FirstOrDefault(x => x.Id == id);
        if (u != null) _db.Remove(u);
        return RedirectToAction(nameof(Index));
    }
}