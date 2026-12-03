using System;
using System.Collections.Generic;
using System.Linq;

internal class Persona
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int Edad { get; set; }
    public override string ToString() => $"{Id} - {Nombre} ({Edad})";
}

class ListasLinqDemo
{
    static void Main()
    {
        var personas = new List<Persona>
        {
            new Persona { Id = 1, Nombre = "Ana", Edad = 25 },
            new Persona { Id = 2, Nombre = "Luis", Edad = 31 },
            new Persona { Id = 3, Nombre = "Marta", Edad = 29 }
        };

        // Agregar
        personas.Add(new Persona { Id = 4, Nombre = "Pedro", Edad = 40 });

        // Recorrer
        Console.WriteLine("Todas las personas:");
        foreach (var p in personas) Console.WriteLine(p);

        // Buscar por ID
        int idBuscado = 2;
        Persona? encontrada = personas.FirstOrDefault(p => p.Id == idBuscado);
        Console.WriteLine(encontrada != null
            ? $"\nEncontrada: {encontrada}"
            : $"\nNo existe ID {idBuscado}");

        // Existe?
        bool existeId3 = personas.Any(p => p.Id == 3);
        Console.WriteLine($"Existe ID 3: {existeId3}");

        // Filtrar
        var mayores30 = personas.Where(p => p.Edad > 30).ToList();
        Console.WriteLine("\nMayores de 30:");
        foreach (var p in mayores30) Console.WriteLine(p);
    }
}