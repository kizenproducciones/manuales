// 04 - Patrón Android básico (Activity + evento + Toast)
// Nota: requiere proyecto Android con layout activity_main.xml
// que contenga EditText idTexto y Button idBoton.

package com.clase2.ejemplojvv

import android.os.Bundle
import android.widget.Button
import android.widget.EditText
import android.widget.Toast
import androidx.appcompat.app.AppCompatActivity

class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)

        val txt = findViewById<EditText>(R.id.idTexto)
        val btn = findViewById<Button>(R.id.idBoton)

        btn.setOnClickListener {
            cargaMensaje(txt.text.toString())
        }
    }

    fun cargaMensaje(mensaje: String) {
        Toast.makeText(this@MainActivity, mensaje, Toast.LENGTH_SHORT).show()
    }
}