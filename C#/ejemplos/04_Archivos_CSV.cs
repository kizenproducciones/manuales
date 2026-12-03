using System;
using System.Collections.Generic;
using System.IO;
using System.Text;

internal class Persona
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public int Edad { get; set; }

    public string ToCsv() => $"{Id},{Nombre},{Edad}";

    public static Persona? FromCsv(string linea)
    {
        var partes = linea.Split(',');
        if (partes.Length != 3) return null;
        if (!int.TryParse(partes[0], out int id)) return null;
        if (!int.TryParse(partes[2], out int edad)) return null;
        return new Persona { Id = id, Nombre = partes[1].Trim(), Edad = edad };
    }
}

class CsvDemo
{
    static void Main()
    {
        string ruta = "personas.csv";
        var personas = new List<Persona>
        {
            new Persona { Id = 1, Nombre = "Ana", Edad = 25 },
            new Persona { Id = 2, Nombre = "Luis", Edad = 31 }
        };

        GrabarCsv(ruta, personas);
        var leidas = LeerCsv(ruta);

        Console.WriteLine("Personas leídas:");
        foreach (var p in leidas) Console.WriteLine($"{p.Id} - {p.Nombre} - {p.Edad}");
    }

    static void GrabarCsv(string ruta, List<Persona> personas)
    {
        using var sw = new StreamWriter(ruta, false, Encoding.UTF8);
        sw.WriteLine("Id,Nombre,Edad");
        foreach (var p in personas)
            sw.WriteLine(p.ToCsv());
    }

    static List<Persona> LeerCsv(string ruta)
    {
        var resultado = new List<Persona>();
        if (!File.Exists(ruta)) return resultado;

        var lineas = File.ReadAllLines(ruta, Encoding.UTF8);
        for (int i = 1; i < lineas.Length; i++) // saltar encabezado
        {
            var p = Persona.FromCsv(lineas[i]);
            if (p != null) resultado.Add(p);
        }
        return resultado;
    }
}