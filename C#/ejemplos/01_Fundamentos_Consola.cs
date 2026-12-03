using System;

class FundamentosConsola
{
    static void Main()
    {
        Console.Write("Ingrese su nombre: ");
        string? nombre = Console.ReadLine();
        if (string.IsNullOrWhiteSpace(nombre))
        {
            Console.WriteLine("Nombre inválido.");
            return;
        }

        int edad = LeerEntero("Ingrese su edad: ");
        double estatura = LeerDouble("Ingrese su estatura (ej: 1.75): ");

        Console.WriteLine();
        Console.WriteLine($"Hola {nombre}, edad: {edad}, estatura: {estatura:F2} m");
        Console.WriteLine(edad >= 18 ? "Mayor de edad." : "Menor de edad.");
    }

    static int LeerEntero(string mensaje)
    {
        while (true)
        {
            Console.Write(mensaje);
            string? input = Console.ReadLine();
            if (int.TryParse(input, out int valor)) return valor;
            Console.WriteLine("Entrada inválida. Intente nuevamente.");
        }
    }

    static double LeerDouble(string mensaje)
    {
        while (true)
        {
            Console.Write(mensaje);
            string? input = Console.ReadLine();
            if (double.TryParse(input, out double valor)) return valor;
            Console.WriteLine("Entrada inválida. Intente nuevamente.");
        }
    }
}