# Checklist de Ensamblaje y Mantenimiento de Hardware

## 1. Seguridad previa

- [ ] Equipo apagado y desconectado de corriente.
- [ ] Periféricos desconectados (monitor, USB, red, audio).
- [ ] Pulsera antiestática colocada o descarga ESD realizada.
- [ ] Área limpia, iluminada y sin líquidos.
- [ ] Herramientas y tornillos organizados.

## 2. Antes de ensamblar (compatibilidad)

- [ ] CPU compatible con socket de placa madre.
- [ ] BIOS/UEFI compatible con CPU (revisar versión si aplica).
- [ ] RAM compatible (tipo DDR, velocidad, capacidad, ranuras).
- [ ] Gabinete soporta factor de forma de placa madre.
- [ ] PSU tiene potencia y conectores suficientes (24p, CPU 8p, PCIe).
- [ ] GPU cabe en gabinete y tiene alimentación requerida.
- [ ] Almacenamiento compatible (SATA/M.2 NVMe/SATA).

## 3. Ensamblaje

- [ ] Standoffs instalados correctamente en gabinete.
- [ ] CPU instalada sin forzar; palanca asegurada.
- [ ] Pasta térmica aplicada correctamente.
- [ ] Cooler/disipador montado y conectado a CPU_FAN.
- [ ] RAM instalada en ranuras recomendadas (dual channel).
- [ ] Placa madre atornillada con firmeza moderada.
- [ ] PSU instalada y orientada para flujo de aire.
- [ ] Conectado ATX 24 pines.
- [ ] Conectado CPU 4/8 pines.
- [ ] Conectado PCIe a GPU (si aplica).
- [ ] Conectados SATA power/data o M.2 instalado.
- [ ] Panel frontal conectado (PWR, RESET, HDD LED, PWR LED).
- [ ] USB/audio frontal conectados.
- [ ] Cableado ordenado, sin obstruir ventiladores.

## 4. Primera prueba (POST)

- [ ] Monitor conectado a salida correcta (GPU dedicada o iGPU).
- [ ] Equipo enciende y muestra POST/BIOS.
- [ ] CPU, RAM y almacenamiento detectados.
- [ ] Temperaturas iniciales normales.
- [ ] Orden de arranque configurado.

## 5. Mantenimiento preventivo

- [ ] Limpieza de polvo (filtros, ventiladores, disipadores).
- [ ] Verificación de temperaturas en reposo y carga.
- [ ] Revisión SMART de discos/SSD.
- [ ] Verificación de actualizaciones críticas (SO, drivers, firmware).
- [ ] Respaldo de datos verificado.
- [ ] Revisión física de cables y conectores.

## 6. Ante fallas

- [ ] Registrar síntoma y cambios recientes.
- [ ] Probar mínimo hardware funcional.
- [ ] Cambiar una variable a la vez.
- [ ] Documentar resultado de cada prueba.