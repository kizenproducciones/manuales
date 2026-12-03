using System;

internal class Individuo
{
    private int id;
    private string nombre;
    private int edad;
    private double peso;
    private double estatura;

    public Individuo(int id, string nombre, int edad, double peso, double estatura)
    {
        Id = id; // Usa propiedad para validar
        Nombre = nombre;
        Edad = edad;
        Peso = peso;
        Estatura = estatura;
    }

    public int Id
    {
        get => id;
        set
        {
            if (value > 0) id = value;
            else throw new ArgumentException("El ID debe ser mayor que 0.");
        }
    }

    public string Nombre
    {
        get => nombre;
        set => nombre = string.IsNullOrWhiteSpace(value)
            ? throw new ArgumentException("Nombre requerido.")
            : value.Trim();
    }

    public int Edad { get => edad; set => edad = value >= 0 ? value : throw new ArgumentException("Edad inválida."); }
    public double Peso { get => peso; set => peso = value > 0 ? value : throw new ArgumentException("Peso inválido."); }
    public double Estatura { get => estatura; set => estatura = value > 0 ? value : throw new ArgumentException("Estatura inválida."); }

    public double CalcularImc() => Math.Round(Peso / Math.Pow(Estatura, 2), 2);

    public override string ToString()
        => $"ID: {Id}, Nombre: {Nombre}, Edad: {Edad}, IMC: {CalcularImc():F2}";
}

// Uso:
// var p = new Individuo(1, "Ana", 30, 65, 1.70);
// Console.WriteLine(p);