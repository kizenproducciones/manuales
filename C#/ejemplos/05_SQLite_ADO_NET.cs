using Microsoft.Data.Sqlite;
using System;
using System.Collections.Generic;

// Requiere: dotnet add package Microsoft.Data.Sqlite

internal class Tarea
{
    public int Id { get; set; }
    public string Nombre { get; set; } = "";
    public bool Completada { get; set; }
    public override string ToString() => $"{Id} | {Nombre} | {(Completada ? "OK" : "Pendiente")}";
}

internal static class Conexion
{
    private static SqliteConnection? _conexion;

    public static SqliteConnection Obtener()
    {
        if (_conexion == null)
        {
            _conexion = new SqliteConnection("Data Source=tareas.db");
            _conexion.Open();
            CrearTabla();
        }
        return _conexion;
    }

    private static void CrearTabla()
    {
        using var cmd = _conexion!.CreateCommand();
        cmd.CommandText = @"
            CREATE TABLE IF NOT EXISTS tareas(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                completada INTEGER NOT NULL
            );";
        cmd.ExecuteNonQuery();
    }
}

internal class RepositorioTareas
{
    public bool Crear(Tarea t)
    {
        using var cmd = Conexion.Obtener().CreateCommand();
        cmd.CommandText = "INSERT INTO tareas(nombre, completada) VALUES(@nombre, @completada);";
        cmd.Parameters.AddWithValue("@nombre", t.Nombre);
        cmd.Parameters.AddWithValue("@completada", t.Completada ? 1 : 0);
        if (cmd.ExecuteNonQuery() == 0) return false;

        using var idCmd = Conexion.Obtener().CreateCommand();
        idCmd.CommandText = "SELECT last_insert_rowid();";
        t.Id = Convert.ToInt32(idCmd.ExecuteScalar());
        return true;
    }

    public List<Tarea> ObtenerTodas()
    {
        using var cmd = Conexion.Obtener().CreateCommand();
        cmd.CommandText = "SELECT id, nombre, completada FROM tareas ORDER BY id;";
        using var reader = cmd.ExecuteReader();
        var lista = new List<Tarea>();
        while (reader.Read())
        {
            lista.Add(new Tarea
            {
                Id = Convert.ToInt32(reader["id"]),
                Nombre = reader["nombre"].ToString() ?? "",
                Completada = Convert.ToInt32(reader["completada"]) == 1
            });
        }
        return lista;
    }

    public bool Actualizar(Tarea t)
    {
        using var cmd = Conexion.Obtener().CreateCommand();
        cmd.CommandText = "UPDATE tareas SET nombre=@nombre, completada=@completada WHERE id=@id;";
        cmd.Parameters.AddWithValue("@nombre", t.Nombre);
        cmd.Parameters.AddWithValue("@completada", t.Completada ? 1 : 0);
        cmd.Parameters.AddWithValue("@id", t.Id);
        return cmd.ExecuteNonQuery() != 0;
    }

    public bool Eliminar(int id)
    {
        using var cmd = Conexion.Obtener().CreateCommand();
        cmd.CommandText = "DELETE FROM tareas WHERE id=@id;";
        cmd.Parameters.AddWithValue("@id", id);
        return cmd.ExecuteNonQuery() != 0;
    }
}

// Uso:
// var repo = new RepositorioTareas();
// repo.Crear(new Tarea { Nombre = "Estudiar SQL con C#", Completada = false });
// foreach (var t in repo.ObtenerTodas()) Console.WriteLine(t);