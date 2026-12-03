using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using System.Text.Json;

internal class Persona
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int Edad { get; set; }
}

class JsonDemo
{
    static void Main()
    {
        string ruta = "personas.json";
        var opciones = new JsonSerializerOptions { WriteIndented = true };

        var personas = new List<Persona>
        {
            new Persona { Id = 1, Nombre = "Ana", Edad = 25 },
            new Persona { Id = 2, Nombre = "Luis", Edad = 31 }
        };

        // Guardar JSON
        string json = JsonSerializer.Serialize(personas, opciones);
        File.WriteAllText(ruta, json, Encoding.UTF8);
        Console.WriteLine("Guardado:\n" + json);

        // Cargar JSON
        if (File.Exists(ruta))
        {
            string contenido = File.ReadAllText(ruta, Encoding.UTF8);
            var cargadas = JsonSerializer.Deserialize<List<Persona>>(contenido) ?? new List<Persona>();
            Console.WriteLine("\nCargadas:");
            foreach (var p in cargadas)
                Console.WriteLine($"{p.Id} - {p.Nombre} - {p.Edad}");
        }
    }
}