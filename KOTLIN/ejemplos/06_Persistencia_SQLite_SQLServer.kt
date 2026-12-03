// 06 - Persistencia: SQLite local (Android) y SQL Server (JDBC/API)
// Nota: ejemplo didáctico. Partes Android requieren Context/proyecto Android.
// JDBC requiere driver SQL Server en proyectos Kotlin/JVM.

import android.content.ContentValues
import android.content.Context
import android.database.sqlite.SQLiteDatabase
import android.database.sqlite.SQLiteOpenHelper
import java.sql.DriverManager

// =======================
// SQLite local (Android)
// =======================
class TareasDbHelper(context: Context) : SQLiteOpenHelper(context, "tareas.db", null, 1) {
    override fun onCreate(db: SQLiteDatabase) {
        db.execSQL("CREATE TABLE tareas(id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, completada INTEGER NOT NULL)")
    }

    override fun onUpgrade(db: SQLiteDatabase, oldVersion: Int, newVersion: Int) {
        db.execSQL("DROP TABLE IF EXISTS tareas")
        onCreate(db)
    }
}

fun insertarTarea(dbHelper: TareasDbHelper, nombre: String): Long {
    val db = dbHelper.writableDatabase
    val values = ContentValues().apply {
        put("nombre", nombre)
        put("completada", 0)
    }
    return db.insert("tareas", null, values) // -1 si falla
}

fun listarTareas(dbHelper: TareasDbHelper): List<String> {
    val db = dbHelper.readableDatabase
    val cursor = db.rawQuery("SELECT id, nombre, completada FROM tareas", null)
    val salida = mutableListOf<String>()
    cursor.use {
        while (it.moveToNext()) {
            val id = it.getInt(it.getColumnIndexOrThrow("id"))
            val nombre = it.getString(it.getColumnIndexOrThrow("nombre"))
            val ok = it.getInt(it.getColumnIndexOrThrow("completada")) == 1
            salida.add("$id - $nombre - $ok")
        }
    }
    return salida
}

// ===============================================
// SQL Server por JDBC (Kotlin/JVM, local o red)
// ===============================================
fun demoSqlServerJdbc() {
    val urlLocal = "jdbc:sqlserver://localhost:1433;databaseName=MiBD;encrypt=true;trustServerCertificate=true"
    val urlRed = "jdbc:sqlserver://192.168.1.50:1433;databaseName=MiBD;encrypt=true;trustServerCertificate=true"
    val usuario = "sa"
    val password = "TuPassword"

    DriverManager.getConnection(urlLocal, usuario, password).use { conn ->
        conn.prepareStatement("SELECT id, nombre FROM Personas WHERE id = ?").use { ps ->
            ps.setInt(1, 1)
            ps.executeQuery().use { rs ->
                while (rs.next()) {
                    println("${rs.getInt("id")} - ${rs.getString("nombre")}")
                }
            }
        }

        conn.prepareStatement("INSERT INTO Personas(nombre, edad) VALUES(?, ?)").use { ps ->
            ps.setString(1, "Ana")
            ps.setInt(2, 25)
            ps.executeUpdate()
        }
    }
}

// Patrón recomendado en Android:
// App Kotlin -> Retrofit/API -> Backend -> SQL Server (local/red)