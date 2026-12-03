// Validación básica de formulario (cliente)
// Usar junto con validación del servidor.

document.addEventListener('DOMContentLoaded', () => {
  const form = document.querySelector('#form-contacto');
  const salida = document.querySelector('#salida');
  if (!form) return;

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const nombre = form.querySelector('[name="nombre"]').value.trim();
    const email = form.querySelector('[name="email"]').value.trim();
    const errores = [];

    if (nombre.length < 2) errores.push('Nombre debe tener al menos 2 caracteres.');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) errores.push('Email inválido.');

    if (errores.length) {
      salida.textContent = errores.join(' ');
      salida.style.color = 'crimson';
      return;
    }

    salida.textContent = `Datos válidos: ${nombre} <${email}>`;
    salida.style.color = 'green';
    // form.submit(); // descomentar si se envía al servidor
  });
});