using Microsoft.EntityFrameworkCore;
using System;
using System.Linq;

// Requiere:
// dotnet add package Microsoft.EntityFrameworkCore.Sqlite

internal class Tarea
{
    public int Id { get; set; }                 // PK por convención
    public required string Nombre { get; set; }  // requerido
    public bool Completada { get; set; }

    public override string ToString() => $"{Id} | {Nombre} | {(Completada ? "OK" : "Pendiente")}";
}

internal class ContextoBD : DbContext
{
    public DbSet<Tarea> Tareas => Set<Tarea>();

    protected override void OnConfiguring(DbContextOptionsBuilder optionsBuilder)
    {
        if (!optionsBuilder.IsConfigured)
            optionsBuilder.UseSqlite("Data Source=tareas_ef.db");
    }
}

class EfCoreDemo
{
    static void Main()
    {
        using var db = new ContextoBD();
        db.Database.EnsureCreated(); // crea BD/tablas si no existen (didáctico)

        // CREATE
        db.Tareas.Add(new Tarea { Nombre = "Aprender EF Core", Completada = false });
        db.SaveChanges();

        // READ
        var tareas = db.Tareas.OrderBy(t => t.Id).ToList();
        foreach (var t in tareas) Console.WriteLine(t);

        // UPDATE
        var primera = db.Tareas.FirstOrDefault();
        if (primera != null)
        {
            primera.Completada = true;
            db.SaveChanges();
        }

        // DELETE
        var eliminar = db.Tareas.FirstOrDefault(t => t.Nombre.Contains("EF Core"));
        if (eliminar != null)
        {
            db.Tareas.Remove(eliminar);
            db.SaveChanges();
        }
    }
}