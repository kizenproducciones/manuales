# Manual de Hardware y Arquitectura de Computadores

> **Descripción:** Referencia didáctica y práctica sobre componentes, ensamblaje, mantenimiento y diagnóstico de hardware de computadores.

## Metadatos

| Campo | Valor |
|---|---|
| **Versión** | 1.2 |
| **Fecha** | 2026-12-03 |
| **Estado** | Vigente |
| **Origen de datos** | `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS` |
| **Fuente específica** | `04_MANUALES\manual-bolsillo-HARDWARE.docx`; `02_SEMESTRES\SEMESTRE-3-PW-POO-TI.ING2-EMP-BD\Hardware_y_Arquitectura\resumenHardware.txt`; `2daeva.txt`; `AUDIO-RECS\Hard-Red1-sintesis.txt`; `02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Hardware_y_Arquitectura\hardware\`. |

## Ficha del documento

| Campo | Detalle |
|---|---|
| **Audiencia** | Estudiantes y técnicos en formación de hardware, soporte y arquitectura de computadores. |
| **Alcance** | Fundamentos, seguridad/ESD, PSU, placa madre, CPU, RAM, almacenamiento, BIOS/UEFI, ensamblaje, mantenimiento y diagnóstico. |
| **Prerrequisitos** | Conocimientos básicos de informática; para prácticas, contar con entorno de laboratorio y medidas ESD. |
| **Cómo usar este manual** | Consultar el índice por componente o tarea; usar la chuleta rápida para repaso y las secciones de diagnóstico ante fallas. |

> **Limitaciones:** Materiales grandes/binarios/PDF/audio no se transcribieron íntegramente. Se priorizó contenido textual extraíble y se sintetizó con criterio didáctico. Las credenciales o datos sensibles de laboratorio no deben reutilizarse.

## Índice

- [1. Conceptos y componentes básicos](#1-conceptos-y-componentes-basicos)
  - [1.1 Hardware, firmware y software](#11-hardware-firmware-y-software)
  - [1.2 Flujo básico de un computador](#12-flujo-basico-de-un-computador)
  - [1.3 Clasificación de sistemas computacionales](#13-clasificacion-de-sistemas-computacionales)
  - [1.4 Componentes internos principales](#14-componentes-internos-principales)
- [2. Seguridad y prevención ESD](#2-seguridad-y-prevencion-esd)
  - [2.1 Seguridad eléctrica](#21-seguridad-electrica)
  - [2.2 Descarga electrostática (ESD)](#22-descarga-electrostatica-esd)
  - [2.3 Herramientas básicas de laboratorio](#23-herramientas-basicas-de-laboratorio)
- [3. Fuente de poder (PSU)](#3-fuente-de-poder-psu)
  - [3.1 Función y principios](#31-funcion-y-principios)
  - [3.2 Factores de forma](#32-factores-de-forma)
  - [3.3 Conectores comunes](#33-conectores-comunes)
  - [3.4 Voltajes de referencia ATX](#34-voltajes-de-referencia-atx)
  - [3.5 Medición segura con multímetro](#35-medicion-segura-con-multimetro)
  - [3.6 Rieles, protecciones y calidad](#36-rieles-protecciones-y-calidad)
- [4. BIOS/UEFI y arranque](#4-biosuefi-y-arranque)
  - [4.1 BIOS, CMOS y batería](#41-bios-cmos-y-bateria)
  - [4.2 POST](#42-post)
  - [4.3 UEFI frente a BIOS](#43-uefi-frente-a-bios)
  - [4.4 Configuración y seguridad](#44-configuracion-y-seguridad)
- [5. CPU (Unidad Central de Procesamiento)](#5-cpu-unidad-central-de-procesamiento)
  - [5.1 Función y arquitectura](#51-funcion-y-arquitectura)
  - [5.2 Sockets y encapsulados](#52-sockets-y-encapsulados)
  - [5.3 Núcleos, caché y rendimiento](#53-nucleos-cache-y-rendimiento)
  - [5.4 Refrigeración](#54-refrigeracion)
- [6. Memoria RAM](#6-memoria-ram)
  - [6.1 Función y características](#61-funcion-y-caracteristicas)
  - [6.2 Tipos de memoria](#62-tipos-de-memoria)
  - [6.3 Formatos y compatibilidad](#63-formatos-y-compatibilidad)
  - [6.4 Verificación de errores](#64-verificacion-de-errores)
- [7. Almacenamiento](#7-almacenamiento)
  - [7.1 Tipos de dispositivos](#71-tipos-de-dispositivos)
  - [7.2 Interfaces y velocidades](#72-interfaces-y-velocidades)
  - [7.3 SSD: confiabilidad y tecnologías](#73-ssd-confiabilidad-y-tecnologias)
  - [7.4 RAID](#74-raid)
- [8. Placa madre, buses y expansión](#8-placa-madre-buses-y-expansion)
  - [8.1 Función de la placa madre](#81-funcion-de-la-placa-madre)
  - [8.2 Chipset y buses](#82-chipset-y-buses)
  - [8.3 Factores de forma](#83-factores-de-forma)
  - [8.4 Ranuras de expansión y tarjetas adaptadoras](#84-ranuras-de-expansion-y-tarjetas-adaptadoras)
- [9. Puertos, conectores y cables](#9-puertos-conectores-y-cables)
  - [9.1 Puertos externos comunes](#91-puertos-externos-comunes)
  - [9.2 Conectores internos y de almacenamiento](#92-conectores-internos-y-de-almacenamiento)
  - [9.3 Video, audio y red](#93-video-audio-y-red)
  - [9.4 USB y otros conectores](#94-usb-y-otros-conectores)
- [10. Gabinete, refrigeración y ensamblaje](#10-gabinete-refrigeracion-y-ensamblaje)
  - [10.1 Gabinete y flujo de aire](#101-gabinete-y-flujo-de-aire)
  - [10.2 Ensamblaje y desarme seguro](#102-ensamblaje-y-desarme-seguro)
- [11. Mantenimiento, diagnóstico y protección eléctrica](#11-mantenimiento-diagnostico-y-proteccion-electrica)
  - [11.1 Mantenimiento preventivo y correctivo](#111-mantenimiento-preventivo-y-correctivo)
  - [11.2 Troubleshooting básico](#112-troubleshooting-basico)
  - [11.3 Protección eléctrica](#113-proteccion-electrica)
  - [11.4 Eliminación segura](#114-eliminacion-segura)
- [12. Chuleta r?pida](#12-chuleta-r?pida)
- [13. Evidencia de laboratorio y diagn?stico t?cnico (03_LAB_TECNICO)](#13-evidencia-de-laboratorio-y-diagn?stico-t?cnico-03_lab_tecnico)
  - [13.1 Captura de evidencia](#131-captura-de-evidencia)
  - [13.2 Flujo de diagn?stico en laboratorio](#132-flujo-de-diagn?stico-en-laboratorio)
  - [13.3 Inventario y reporte t?cnico](#133-inventario-y-reporte-t?cnico)
  - [13.4 Buenas pr?cticas y sanitizaci?n](#134-buenas-pr?cticas-y-sanitizaci?n)
- [Control de cambios](#control-de-cambios)

---

## 1. Conceptos y componentes básicos

![Flujo básico de un computador](./img/flujo_computador.svg)

*Cómo leer el diagrama: los datos entran, la CPU/RAM los procesan, se almacenan y se entregan como salida.*

- **Para qué sirve:** entender la función de cada componente antes de armar o diagnosticar.
- **Cuándo usarlo:** al estudiar arquitectura o identificar cuellos de botella.
- **Error común:** confundir memoria RAM con disco/SSD.

### 1.1 Hardware, firmware y software

Un **sistema computacional** es un conjunto de elementos electrónicos (hardware) que interactúan para procesar y almacenar información según instrucciones (software).

| Componente | Descripción | Ejemplos |
|---|---|---|
| **Hardware** | Parte física y tangible del sistema | CPU, RAM, SSD, placa madre, PSU, cables |
| **Firmware** | Software incrustado en hardware, en memoria no volátil | BIOS/UEFI, firmware de SSD, router, impresora |
| **Software** | Programas ejecutados por el sistema | Sistema operativo, aplicaciones, controladores |

### 1.2 Flujo básico de un computador

```text
Entrada ──> CPU / Procesamiento <──> Memoria RAM <──> Almacenamiento
                  │                         │
                  └── Placa madre / buses / chipset ──> Salida / Periféricos
                                    │
                              Fuente de poder
```

- **Entrada**: teclado, mouse, micrófono, escáner, cámara, sensores.
- **Procesamiento**: la CPU ejecuta instrucciones; la GPU procesa gráficos.
- **Memoria**: la RAM almacena temporalmente datos e instrucciones en uso.
- **Almacenamiento**: HDD/SSD guarda datos de forma persistente.
- **Salida**: monitor, impresora, parlantes, auriculares, proyector.

### 1.3 Clasificación de sistemas computacionales

| Tipo | Características | Uso típico |
|---|---|---|
| **Portátil / Notebook** | Compacto, batería, componentes integrados | Movilidad, estudio, oficina |
| **Desktop / PC** | Modular, fácil de ampliar y reparar | Hogar, oficina, laboratorio |
| **Workstation** | CPU/RAM/GPU potentes, alta confiabilidad | CAD/CAM, diseño, desarrollo, ciencia |
| **Servidor** | Multiusuario, almacenamiento/red robusta, operación continua | Servicios, BD, virtualización |
| **Mainframe** | Gran capacidad, procesamiento masivo, acceso por terminales | Bancos, gobierno, grandes corporaciones |
| **Cliente pesado (thick)** | Procesa localmente, tiene SO y almacenamiento propio | Trabajo de escritorio tradicional |
| **Cliente ligero (thin)** | Depende de servidor remoto, poco almacenamiento local | Entornos corporativos centralizados |

### 1.4 Componentes internos principales

| Componente | Función principal |
|---|---|
| **Placa madre** | Interconecta todos los componentes mediante buses y chipset |
| **CPU** | Ejecuta instrucciones y coordina el procesamiento |
| **RAM** | Memoria temporal de trabajo |
| **PSU** | Convierte AC a DC y alimenta componentes |
| **Almacenamiento** | Guarda datos y SO (HDD, SSD, NVMe) |
| **GPU / tarjeta de video** | Procesa y genera salida gráfica |
| **Gabinete** | Protege, organiza y facilita ventilación |
| **Refrigeración** | Disipa calor de CPU, GPU y componentes |

![Placa madre con componentes identificados](ejemplos/placaMadre.png)

---

## 2. Seguridad y prevención ESD

![Diagnóstico básico de hardware](./img/diagnostico_hardware.svg)

*Cómo leer el diagrama: avanza desde el síntoma hasta la causa, cambiando una variable a la vez.*

- **Para qué sirve:** diagnosticar fallas de forma ordenada y segura.
- **Cuándo usarlo:** ante equipos que no encienden, reinician o fallan intermitentemente.
- **Error común:** manipular hardware sin prevenir ESD o sin desconectar energía.

### 2.1 Seguridad eléctrica

- **Desconectar** el equipo antes de abrirlo, salvo mediciones controladas y autorizadas.
- **No intercambiar** adaptadores o cables AC entre dispositivos distintos.
- **Verificar** el voltaje de entrada de la PSU (selector 115/230 V o detección automática según modelo).
- **Nunca abrir la fuente de poder**: contiene capacitores que pueden retener carga peligrosa aun desconectada.
- **Respetar normas del taller**: sin alimentos ni bebidas, pasillos despejados, autorización para cambios.
- **Consultar manuales** antes de intervenir componentes de alto voltaje (impresoras, fuentes, monitores).

### 2.2 Descarga electrostática (ESD)

La **ESD** (Electrostatic Discharge) es la transferencia de carga eléctrica entre superficies con distinto potencial. Una persona puede sentir una descarga desde ~3000 V, pero componentes electrónicos pueden dañarse con descargas mucho menores, a veces sin síntomas visibles inmediatos.

**Prevención:**

- Usar **pulsera antiestática** conectada a tierra.
- Trabajar sobre **alfombrilla antiestática**.
- Guardar componentes en **bolsas antiestáticas** hasta instalarlos.
- Tocar una superficie metálica conectada a tierra antes de manipular componentes.
- Evitar alfombras, ropa sintética y ambientes secos cuando sea posible.
- Manipular tarjetas por los bordes, evitando contactos y pines.

### 2.3 Herramientas básicas de laboratorio

| Herramienta | Uso |
|---|---|
| Destornillador Phillips #1/#2 | Tornillos de gabinete, placa, discos |
| Destornillador plano | Ajustes puntuales (con cuidado) |
| Pulsera/alfombrilla antiestática | Prevención ESD |
| Pinzas / recogedor de tornillos | Manipular tornillos pequeños |
| Bridas o velcro | Ordenamiento de cables |
| Aire comprimido / brocha antiestática | Limpieza de polvo |
| Pasta térmica | Interfaz CPU-disipador |
| Multímetro | Medición de voltajes DC y continuidad |
| Linterna | Inspección interna |
| USB booteable / herramientas SW | Diagnóstico e instalación de SO |

---

## 3. Fuente de poder (PSU)

### 3.1 Función y principios

La **fuente de poder** (PSU, Power Supply Unit) convierte corriente alterna (AC) de la red en corriente continua (DC) de bajo voltaje para los componentes internos.

- **AC (corriente alterna)**: cambia de dirección periódicamente. En Chile, suministro típico ~220 V a 60 Hz.
- **DC (corriente continua)**: fluye en una sola dirección; los componentes usan típicamente +3.3 V, +5 V y +12 V.

### 3.2 Factores de forma

| Tipo | Característica |
|---|---|
| **AT** | Antiguo, obsoleto |
| **ATX** | Estándar común en desktop |
| **ATX12V** | Evolución ATX con conector CPU 4/8 pines |
| **EPS12V** | Orientado a servidores/workstations de alta demanda |
| **SFX / TFX / FlexATX** | Formatos para gabinetes compactos o específicos |

### 3.3 Conectores comunes

| Conector | Pines | Voltajes/cables típicos | Uso |
|---|---:|---|---|
| **ATX principal** | 20/24 | +3.3V (naranja), +5V (rojo), +12V (amarillo), GND (negro), PS_ON (verde), +5VSB (morado), Power Good (gris) | Alimenta la placa madre |
| **ATX12V / EPS CPU** | 4/8 (4+4) | +12V (amarillo), GND (negro) | Alimenta CPU |
| **Molex** | 4 | +12V (amarillo), +5V (rojo), GND (negros) | IDE antiguos, ventiladores, accesorios |
| **SATA power** | 15 | +3.3V, +5V, +12V, GND | HDD/SSD SATA, unidades ópticas |
| **PCIe** | 6/8 (6+2) | +12V, GND | Tarjetas gráficas |

### 3.4 Voltajes de referencia ATX

| Color | Voltaje / Señal | Función típica |
|---|---|---|
| Amarillo | +12 V | CPU, GPU, ventiladores, motores |
| Rojo | +5 V | Lógica, algunos circuitos/USB |
| Naranja | +3.3 V | RAM, chipset, lógica moderna |
| Negro | 0 V / GND | Tierra |
| Verde | PS_ON | Señal de encendido (puente a GND para prueba) |
| Morado | +5VSB | Standby (energía con equipo apagado) |
| Gris | Power Good | Señal de que los voltajes son correctos |
| Azul | -12 V | Uso legado (presente en algunos conectores) |

### 3.5 Medición segura con multímetro

> **Precaución:** realizar solo en prácticas controladas. No abrir la PSU. No provocar cortocircuitos.

1. **Preparar**: fuente desconectada de carga crítica; identificar conectores y cables.
2. **Puente ATX**: conectar el cable **verde (PS_ON)** con un **negro (GND)** para encender la fuente fuera de la placa madre.
3. **Configurar multímetro**: modo DC/VCC, escala adecuada. Punta negra en GND, punta roja en el cable a medir.
4. **Medir**: registrar voltajes en ATX 24 pines, Molex y conector P4/EPS según corresponda.
5. **Sin puente**: normalmente no hay voltajes útiles en líneas principales; el **+5VSB (morado)** puede estar presente en standby.
6. **Comparar**: contrastar con valores esperados. Desviaciones significativas pueden indicar falla.

### 3.6 Rieles, protecciones y calidad

| Aspecto | Descripción |
|---|---|
| **Riel único** | Todo el +12V en un circuito; simple, pero un cortocircuito puede afectar más |
| **Riel múltiple** | Divide +12V en circuitos con límites de amperaje; mejor distribución/protección |
| **Protecciones** | OCP, OVP, UVP, SCP, OTP (según modelo/calidad) |
| **Certificación** | 80 PLUS y otras certificaciones orientan eficiencia |
| **Potencia real** | Dimensionar según consumo real de CPU, GPU, discos y expansión |

---

## 4. BIOS/UEFI y arranque

### 4.1 BIOS, CMOS y batería

- **BIOS** (Basic Input/Output System): firmware que inicializa hardware, ejecuta POST y permite cargar el sistema operativo. Se almacena en memoria no volátil (ROM/Flash).
- **CMOS**: memoria donde se guardan parámetros de configuración (fecha/hora, orden de arranque, dispositivos). Históricamente era un chip separado; en equipos modernos suele integrarse en el chipset/PCH.
- **Batería CR2032**: mantiene la configuración del CMOS y el reloj cuando el equipo está apagado. Si falla, pueden perderse ajustes y la fecha/hora.

```text
BIOS/UEFI (firmware, no volátil)  <---->  CMOS (configuración, volátil)
                                                │
                                         Batería CR2032
```

### 4.2 POST

El **POST** (Power-On Self-Test) es el autodiagnóstico que ejecuta la BIOS/UEFI al encender el equipo. Verifica componentes básicos como CPU, RAM, video, teclado y dispositivos de arranque.

- Si detecta fallas, puede emitir **códigos de sonido** o mostrar mensajes/códigos en pantalla.
- Los códigos varían por fabricante: consultar documentación de la placa base.
- Prueba básica de laboratorio: retirar módulos RAM (con equipo apagado y seguro) para verificar que el POST reporte ausencia de memoria.

### 4.3 UEFI frente a BIOS

| Característica | BIOS tradicional | UEFI |
|---|---|---|
| Interfaz | Texto | Gráfica, soporte mouse (según implementación) |
| Modo de ejecución | 16 bits | 32/64 bits |
| Discos de arranque | Limitado (MBR, 2.2 TB) | Soporta GPT y discos grandes |
| Arranque | Más lento | Generalmente más rápido |
| Seguridad | Básica (contraseñas) | Secure Boot, TPM, opciones avanzadas |
| Actualización | Limitada | Puede soportar actualización más flexible |

### 4.4 Configuración y seguridad

**Opciones habituales en BIOS/UEFI/CMOS Setup:**

- Fecha y hora del sistema.
- Orden de arranque (HDD/SSD, USB, DVD, red/PXE).
- Habilitar/deshabilitar dispositivos integrados (audio, LAN, Wi-Fi, USB, SATA).
- Parámetros de energía (ACPI, suspensión).
- Contraseñas de acceso y administrador.
- Secure Boot, TPM, cifrado de disco, LoJack (según equipo).
- Cargar valores por defecto (útil ante mala configuración).

**Buenas prácticas:**
- Documentar cambios antes de modificarlos.
- No cambiar opciones avanzadas sin comprender su efecto.
- Restablecer valores por defecto si el equipo no inicia tras un cambio.

---

## 5. CPU (Unidad Central de Procesamiento)

### 5.1 Función y arquitectura

La **CPU** interpreta y ejecuta instrucciones, realiza cálculos y coordina el flujo de datos entre los componentes del sistema.

| Arquitectura | Característica | Implicancia |
|---|---|---|
| **CISC** | Conjunto complejo de instrucciones | Menos pasos por operación, instrucciones más ricas |
| **RISC** | Conjunto reducido de instrucciones | Instrucciones simples, ejecución rápida |

- **32 bits vs 64 bits**: un CPU de 64 bits procesa bloques mayores y maneja más memoria direccionable. Un CPU de 64 bits puede ejecutar SO/aplicaciones de 32 bits (según plataforma), pero no al revés.
- **Virtualización**: permite ejecutar múltiples máquinas virtuales con soporte de hardware (Intel VT-x / AMD-V).

### 5.2 Sockets y encapsulados

El **socket** es la conexión física entre CPU y placa madre. Debe ser compatible en tipo, chipset y soporte de BIOS/UEFI.

| Tipo | Descripción | Ejemplo típico |
|---|---|---|
| **LGA** (Land Grid Array) | Pines/contactos en el socket | Intel (muchas generaciones) |
| **PGA** (Pin Grid Array) | Pines en el procesador | AMD (varias generaciones) |

> Antes de instalar o actualizar CPU, verificar compatibilidad de socket, chipset, BIOS y TDP.

### 5.3 Núcleos, caché y rendimiento

- **Núcleos**: unidades de procesamiento dentro del CPU. Más núcleos permiten mejor paralelismo en cargas adecuadas.
- **Hilos (threads)**: secuencias de ejecución; tecnologías como Hyper-Threading/SMT mejoran aprovechamiento.
- **Caché**: memoria muy rápida cercana al CPU.
  - **L1**: más rápida y pequeña, integrada en el núcleo.
  - **L2**: mayor capacidad, muy rápida.
  - **L3**: compartida, mayor capacidad, más lenta que L1/L2.
- **Frecuencia**: medida en MHz/GHz; no es el único indicador de rendimiento.
- **Overclocking**: operar sobre especificación; puede aumentar rendimiento pero también calor, consumo y riesgo. Requiere refrigeración y estabilidad adecuadas.

### 5.4 Refrigeración

La CPU genera calor y requiere disipación adecuada para evitar throttling o daño.

| Tipo | Descripción | Uso |
|---|---|---|
| **Disipador pasivo** | Aletas metálicas sin ventilador | Casos específicos, bajo TDP |
| **Aire (activo)** | Disipador + ventilador | Más común en desktop |
| **Líquida (AIO/custom)** | Bloque, bomba, radiador | Alto rendimiento, overclock, estética |

**Buenas prácticas:**
- Aplicar pasta térmica en cantidad adecuada.
- Asegurar presión uniforme del montaje.
- Verificar flujo de aire del gabinete.
- Monitorear temperaturas en carga.

---

## 6. Memoria RAM

### 6.1 Función y características

La **RAM** (Random Access Memory) es memoria de trabajo volátil: almacena temporalmente datos e instrucciones que la CPU usa activamente. Al apagar el equipo, su contenido se pierde.

- Más RAM disponible suele mejorar la multitarea y reducir uso de disco como memoria virtual.
- La capacidad máxima depende de la placa madre, CPU y sistema operativo.

### 6.2 Tipos de memoria

| Tipo | Característica | Uso/nota |
|---|---|---|
| **SRAM** | Muy rápida, costosa | Caché de CPU (L1/L2/L3) |
| **DRAM** | Más lenta que SRAM, económica | Base de la RAM principal |
| **SDRAM** | Sincronizada con reloj del sistema | Antecesora de DDR |
| **DDR SDRAM** | Doble transferencia por ciclo | DDR, DDR2, DDR3, DDR4, DDR5 |
| **GDDR** | Optimizada para gráficos | Memoria de GPU |

**Comparativa DDR3 vs DDR4 (referencial de fuentes):**

| Característica | DDR3 | DDR4 |
|---|---|---|
| Lanzamiento | 2007 | 2014 |
| Voltaje típico | 1.35–1.5 V | 1.2 V (aprox.) |
| Contactos DIMM | 240 | 288 |
| Frecuencias/tasas | Menores | Mayores |

> Los módulos DDR no son intercambiables físicamente entre generaciones por muescas distintas.

### 6.3 Formatos y compatibilidad

| Formato | Uso común |
|---|---|
| **DIMM** | PCs de escritorio/servidores |
| **SO-DIMM** | Notebooks y equipos compactos |

**Compatibilidad a verificar:**
- Tipo (DDR4, DDR5, etc.).
- Capacidad máxima por ranura y total.
- Frecuencia soportada por placa/CPU.
- Canales (dual/quad channel) para mejor rendimiento.
- ECC/No-ECC según plataforma.

### 6.4 Verificación de errores

| Método | Descripción |
|---|---|
| **No parity** | No verifica errores |
| **Parity** | Detecta algunos errores usando bit de paridad |
| **ECC** | Detecta y corrige ciertos errores; común en servidores/workstations |

---

## 7. Almacenamiento

### 7.1 Tipos de dispositivos

| Tipo | Tecnología | Ventajas | Desventajas |
|---|---|---|---|
| **HDD** | Magnética, partes móviles | Bajo costo por GB, alta capacidad | Más lento, ruido, sensible a golpes |
| **SSD SATA** | Flash NAND | Rápido, silencioso, resistente a golpes | Más caro por GB que HDD |
| **SSD NVMe (M.2/PCIe)** | Flash NAND + protocolo NVMe | Muy alta velocidad y baja latencia | Requiere compatibilidad, puede requerir disipación |
| **SSHD** | Híbrido (HDD + caché flash) | Mejor que HDD en algunos accesos | No iguala a SSD puro |
| **Óptico (CD/DVD/BD)** | Láser | Portabilidad, distribución | Baja capacidad/velocidad relativa |
| **Cinta** | Magnética secuencial | Respaldo/archivo masivo | Acceso secuencial, lento para uso diario |

### 7.2 Interfaces y velocidades

| Interfaz | Tipo | Velocidad teórica máxima (referencial) | Observación |
|---|---:|---:|---|
| **PATA/IDE** | Paralelo | 133 MB/s | Obsoleto |
| **SATA I** | Serial | 1.5 Gb/s | Legado |
| **SATA II** | Serial | 3 Gb/s | Legado |
| **SATA III** | Serial | 6 Gb/s | Común en HDD/SSD SATA |
| **SAS** | Serial | Variable (alto rendimiento) | Servidores/enterprise |
| **NVMe/PCIe** | Serial/PCIe | Muy superior a SATA | Depende de versión PCIe y lanes |

> Nota: la velocidad real depende del dispositivo, controlador, cable, cola de comandos y carga de trabajo.

### 7.3 SSD: confiabilidad y tecnologías

- **Memoria flash NAND**: almacena datos en celdas; las escrituras/borrados degradan celdas con el tiempo.
- **TBW** (Terabytes Written): total de datos que se pueden escribir antes del límite estimado.
- **DWPD/MTBF**: métricas de resistencia/confiabilidad según fabricante.
- **NVMe**: protocolo diseñado para aprovechar baja latencia de SSD sobre PCIe.
- **TRIM**: ayuda al SO a informar bloques no usados para mantener rendimiento.

### 7.4 RAID

**RAID** (Redundant Array of Independent Disks) combina múltiples discos para rendimiento, redundancia o ambos. No reemplaza respaldos.

| Nivel | Mín. discos | Característica | Ventaja | Desventaja |
|---|---:|---|---|---|
| **RAID 0** | 2 | Striping | Alto rendimiento/capacidad | Sin tolerancia a fallas |
| **RAID 1** | 2 | Mirroring | Redundancia | Capacidad útil 50% |
| **RAID 5** | 3 | Striping con paridad | Balance rendimiento/capacidad/tolerancia | Reconstrucción costosa |
| **RAID 6** | 4 | Doble paridad | Tolera 2 fallas | Escrituras más costosas |
| **RAID 10 (1+0)** | 4 | Espejo + striping | Buen rendimiento y tolerancia | Costo/capacidad útil reducida |

---

## 8. Placa madre, buses y expansión

### 8.1 Función de la placa madre

La **placa madre** (motherboard) es la PCB principal que interconecta CPU, RAM, almacenamiento, expansión, puertos y energía. Define compatibilidad física y lógica del sistema.

**Componentes típicos:**
- Socket de CPU.
- Ranuras DIMM para RAM.
- Chipset / PCH.
- Ranuras PCIe.
- Conectores SATA/M.2.
- Conectores de energía ATX/EPS.
- Chip BIOS/UEFI.
- Batería CMOS.
- Conectores panel frontal, USB, audio.
- Panel I/O trasero.

![Chipset y componentes de placa madre](ejemplos/chipsPlacaMadre.png)

### 8.2 Chipset y buses

- **Chipset**: conjunto de controladores que gestiona la comunicación entre CPU, memoria, almacenamiento, USB, PCIe y otros dispositivos.
- **Arquitectura clásica**: puente norte (RAM/GPU, alta velocidad) y puente sur (E/S, almacenamiento, USB). En arquitecturas modernas, muchas funciones se integran en CPU/PCH.
- **Bus**: canal de comunicación de datos, direcciones y control.

| Bus / interfaz | Uso principal | Observación |
|---|---|---|
| **PCIe** | GPU, NIC, SSD NVMe, tarjetas expansión | Lanes x1/x4/x8/x16 |
| **SATA** | HDD/SSD/ópticas | Común, menor rendimiento que NVMe |
| **USB** | Periféricos externos/internos | Versiones y conectores variados |
| **DMI / enlaces internos** | CPU-chipset | Depende de plataforma |

### 8.3 Factores de forma

El **factor de forma** define dimensiones, puntos de montaje, disposición y compatibilidad con gabinete/fuente.

| Factor de forma | Tamaño aproximado | Característica |
|---|---|---|
| **ATX** | 305 x 244 mm | Estándar, buena expansión |
| **Micro-ATX** | 244 x 244 mm | Más compacto, menos ranuras |
| **Mini-ITX** | 170 x 170 mm | Compacto, expansión limitada |

> También existen E-ATX, FlexATX, Mini-ATX, Nano/Pico-ITX, BTX y otros; la compatibilidad depende de gabinete y PSU.

![Factores de forma](ejemplos/factorForma.png)

### 8.4 Ranuras de expansión y tarjetas adaptadoras

**Ranuras:**
- **PCIe x1/x4/x8/x16**: estándar actual para expansión.
- **PCI/AGP**: legados.

**Tarjetas adaptadoras comunes:**
- Video/GPU.
- Sonido.
- Red (Ethernet/Wi-Fi).
- Captura de video.
- Controladoras USB/SATA/eSATA.
- Tarjetas de expansión NVMe.

---

## 9. Puertos, conectores y cables

### 9.1 Puertos externos comunes

| Puerto | Tipo | Uso típico | Entrada/Salida |
|---|---|---|---|
| **USB-A** | Datos/energía | Periféricos generales | Ambos |
| **USB-C** | Datos/energía/video (según modo) | Dispositivos modernos | Ambos |
| **HDMI** | Video/audio digital | Monitor, TV, proyector | Salida (normalmente) |
| **DisplayPort** | Video/audio digital | Monitores, alta tasa refresco | Salida |
| **VGA (DE-15)** | Video analógico | Monitores/proyectores antiguos | Salida |
| **DVI** | Video digital/analógico según variante | Monitores | Salida |
| **RJ-45** | Red Ethernet | LAN | Ambos |
| **Jack 3.5 mm** | Audio analógico | Micrófono, auriculares, altavoces | Entrada/Salida |
| **PS/2** | Teclado/mouse legado | Periféricos antiguos | Entrada |
| **Serial (DB-9/COM)** | Comunicación serial | Equipos industriales/legados | Ambos |
| **Paralelo (DB-25/LPT)** | Comunicación paralela | Impresoras antiguas | Ambos |

### 9.2 Conectores internos y de almacenamiento

| Conector | Uso | Nota |
|---|---|---|
| **SATA data** | Conexión de datos HDD/SSD/óptica | Cable en forma de L |
| **SATA power** | Alimentación SATA | Desde PSU |
| **M.2** | SSD NVMe/SATA, tarjetas Wi-Fi | Ver tipo de llave y soporte |
| **Molex** | Alimentación legacy/accesorios | 4 pines |
| **Header USB** | Puertos USB frontales | Conectar con cuidado al pinout |
| **Panel frontal** | Power, reset, LEDs | Revisar manual de placa madre |

### 9.3 Video, audio y red

**Video:**
- **VGA**: analógico, legado.
- **DVI**: DVI-D (digital), DVI-A (analógico), DVI-I (integrado).
- **HDMI**: audio y video digital en un solo cable.
- **DisplayPort**: alto ancho de banda, común en monitores PC.
- **Thunderbolt**: transporte de datos/video/energía (según versión).

**Audio:**
- **Verde**: salida de línea/auriculares.
- **Rosa**: micrófono.
- **Azul**: entrada de línea.
- **Naranja/Negro**: salidas surround (según configuración).
- **S/PDIF**: audio digital óptico o coaxial.

**Red:**
- **RJ-45 / UTP**: cobre trenzado para Ethernet.
- **STP/FTP/SFTP**: variantes blindadas para ambientes con interferencia.
- **Fibra óptica**: mayor distancia y inmunidad a EMI; conectores comunes LC, SC, ST.
- **Coaxial**: usado en TV/cable y aplicaciones específicas; conectores BNC/F.

### 9.4 USB y otros conectores

| Conector | Característica |
|---|---|
| **USB Type-A** | Rectangular, muy común |
| **USB Type-B** | Cuadrado/biselado, impresoras y dispositivos |
| **Mini-USB** | Legado en cámaras/dispositivos antiguos |
| **Micro-USB** | Común en dispositivos antiguos |
| **USB-C** | Reversible, estándar moderno |
| **Lightning** | Propietario Apple (legacy en muchos dispositivos) |

> No confundir conector físico (USB-C) con versión/protocolo (USB 2.0, 3.x, USB4, DisplayPort Alt Mode).

![Conectores y puertos](ejemplos/conectores.png)

---

## 10. Gabinete, refrigeración y ensamblaje

### 10.1 Gabinete y flujo de aire

El **gabinete** aloja y protege componentes, facilita el montaje y organiza el flujo de aire.

- **Factores de forma comunes**: torre completa, mid tower, mini tower, SFF, todo en uno.
- **Flujo de aire**: idealmente ingreso de aire fresco frontal/inferior y extracción de aire caliente trasera/superior.
- **Gestión de cables**: mejora flujo de aire, mantenimiento y seguridad.
- **Filtros de polvo**: reducen acumulación; requieren limpieza periódica.

### 10.2 Ensamblaje y desarme seguro

**Antes de empezar:**
- Planificar compatibilidad (CPU/socket/chipset, RAM, PSU, gabinete).
- Preparar superficie limpia, herramientas y ESD.
- Desconectar energía y descargar estática.

**Secuencia sugerida de ensamblaje:**
1. Preparar gabinete (standoffs, I/O shield si aplica).
2. Instalar CPU, RAM y M.2 en placa madre (fuera o dentro según comodidad).
3. Montar disipador/refrigeración y conectar ventilador CPU_FAN.
4. Instalar PSU y enrutar cables principales.
5. Montar placa madre en gabinete.
6. Instalar almacenamiento, GPU y tarjetas de expansión.
7. Conectar energía (24p ATX, 4/8p CPU, PCIe, SATA).
8. Conectar panel frontal, USB, audio y ventiladores.
9. Verificar conexiones, encender y configurar BIOS/UEFI.

**Desarme seguro:**
- Apagar, desconectar cable de poder y periféricos.
- Descargar estática.
- Documentar conexiones (fotos/etiquetas).
- Retirar componentes con cuidado, sin forzar conectores.

---

## 11. Mantenimiento, diagnóstico y protección eléctrica

### 11.1 Mantenimiento preventivo y correctivo

**Preventivo:**
- Limpieza de polvo (aire comprimido, brocha antiestática).
- Revisión de temperaturas y ventiladores.
- Verificación de cables y conectores.
- Actualizaciones de firmware/SO/controladores con respaldo previo.
- Monitoreo de estado de discos (SMART).

**Correctivo:**
- Identificar síntoma, aislar causa, reemplazar/reparar componente.
- Probar cambios de a uno para evitar confusión.
- Registrar intervención y resultado.

### 11.2 Troubleshooting básico

**Metodología:**
1. Identificar el problema y recopilar información.
2. Formular hipótesis (alimentación, RAM, GPU, almacenamiento, configuración).
3. Probar causas probables de menor a mayor intrusión.
4. Verificar solución y documentar.

| Síntoma | Posibles causas | Verificaciones iniciales |
|---|---|---|
| No enciende | PSU, cable, botón power, placa madre | Cable/interruptor PSU, voltaje, conexiones frontales |
| Enciende pero no da video | RAM, GPU, monitor/cable, BIOS | Reasentar RAM/GPU, probar otro video/cable, pitidos POST |
| Reinicios aleatorios | Temperatura, PSU, RAM, drivers | Temperaturas, eventos, pruebas de memoria |
| Lentitud | RAM insuficiente, HDD saturado, malware, temperatura | Uso de recursos, SMART, temperatura, procesos |
| No detecta disco | Cable, puerto, BIOS, disco dañado | Revisar SATA/M.2, energía, BIOS/UEFI, otro puerto |

### 11.3 Protección eléctrica

| Problema | Descripción | Protección |
|---|---|---|
| **Apagón** | Pérdida total de energía | UPS |
| **Baja tensión (brownout)** | Caída sostenida de voltaje | UPS/estabilizador según caso |
| **Sobrevoltaje** | Aumento sostenido sobre lo normal | Protector/UPS |
| **Pico (spike)** | Aumento brusco y breve | Supresor de picos |
| **Ruido** | Interferencia eléctrica | Acondicionamiento/UPS de calidad |

- **Supresor de picos**: desvía excesos a tierra; no reemplaza UPS.
- **UPS**: entrega energía temporal y estabiliza ante fallas; permite apagado seguro.
- **SPS**: similar a UPS pero con conmutación más lenta; menor protección.

### 11.4 Eliminación segura

- Seguir normativa local para residuos electrónicos (RAEE/e-waste).
- Manejar con cuidado baterías, tóner, pilas, químicos y pantallas.
- Consultar **SDS/MSDS** (hojas de datos de seguridad) para materiales peligrosos.
- Borrar o destruir datos antes de desechar discos/medios.

---

## 12. Chuleta rápida

| Área | Puntos clave |
|---|---|
| **ESD** | Pulsera/alfombrilla, bolsas antiestáticas, tocar tierra, no manipular pines |
| **PSU** | No abrir; verde+negro = PS_ON; medir DC; verificar +12V/+5V/+3.3V/+5VSB |
| **BIOS/UEFI** | POST al inicio; CMOS guarda config; CR2032 mantiene; Secure Boot en UEFI |
| **CPU** | Verificar socket/chipset/TDP; pasta térmica; refrigeración adecuada |
| **RAM** | Volátil; DDR no intercambiable entre generaciones; verificar capacidad/frecuencia |
| **Almacenamiento** | HDD barato/capacidad; SSD rápido; NVMe muy rápido; RAID no es backup |
| **Buses** | PCIe para expansión alta velocidad; SATA para almacenamiento común; USB para periféricos |
| **Puertos** | HDMI/DP video digital; RJ-45 red; USB-C reversible; distinguir conector vs protocolo |
| **Diagnóstico** | Cambiar una variable a la vez; revisar alimentación, POST, RAM, cables, temperaturas |
| **Protección eléctrica** | Supresor para picos; UPS para apagones/bajones y apagado seguro |

---



## 13. Evidencia de laboratorio y diagn?stico t?cnico (03_LAB_TECNICO)

> **Fuente:** `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS\03_LAB_TECNICO\` (RED-LAB-EST/TEST-RED, scripts de diagn?stico y reportes de laboratorio).  
> **Nota de sanitizaci?n:** no incluir credenciales, seriales sensibles, licencias ni datos personales en evidencias compartidas.

### 13.1 Captura de evidencia

Antes de intervenir hardware, captura el estado base del equipo. Esto permite comparar antes/despu?s y evita diagn?sticos por suposici?n.

```bat
:: Evidencia base Windows (ejecutar como usuario con permisos adecuados)
systeminfo > evidencias\%COMPUTERNAME%_systeminfo.txt
wmic cpu get Name,NumberOfCores,NumberOfLogicalProcessors > evidencias\%COMPUTERNAME%_cpu.txt
wmic memorychip get Capacity,Speed,Manufacturer,PartNumber > evidencias\%COMPUTERNAME%_ram.txt
wmic diskdrive get Model,Size,Status > evidencias\%COMPUTERNAME%_discos.txt
ipconfig /all > evidencias\%COMPUTERNAME%_red.txt
```

| Evidencia | Para qu? sirve | Cu?ndo capturar |
|---|---|---|
| `systeminfo` | SO, BIOS/UEFI, RAM instalada, hotfixes | Inicio y cierre |
| CPU/RAM/disco (WMIC/PowerShell) | Inventario hardware r?pido | Recepci?n, upgrades |
| `ipconfig /all` | Estado de red del equipo | Fallas de conectividad |
| Fotos/etiquetas | Estado f?sico, cableado, puertos | Antes de desarme |
| Reporte con timestamp | Trazabilidad | Siempre |

### 13.2 Flujo de diagn?stico en laboratorio

```text
S?ntoma reportado
  -> Capturar evidencia base (sin cambiar nada)
  -> Inspecci?n visual/seguridad (energ?a, ESD, cables)
  -> Aislar subsistema (energ?a, POST, RAM, disco, temperatura, red)
  -> Probar una variable a la vez
  -> Reemplazar con pieza conocida buena (si aplica)
  -> Verificar soluci?n y documentar
```

- **Para qu? sirve:** evitar cambios aleatorios que ocultan la causa real.
- **Cu?ndo usarlo:** ante no enciende, reinicios, lentitud, sobrecalentamiento, fallas de disco/red.
- **Error com?n:** cambiar varias piezas a la vez sin evidencia previa.

### 13.3 Inventario y reporte t?cnico

| Campo | Ejemplo |
|---|---|
| ID equipo | LAB-PC-01 |
| Fecha/hora | 2026-12-03 10:30 |
| T?cnico | Nombre |
| S?ntoma | No inicia SO |
| Evidencia capturada | systeminfo, foto POST, beep code |
| Pruebas realizadas | RAM reseat, prueba con m?dulo conocido bueno |
| Causa probable/confirmada | M?dulo RAM defectuoso |
| Acci?n | Reemplazo de RAM |
| Verificaci?n | POST OK, SO inicia, memtest OK |
| Pendientes/riesgos | Respaldar datos, monitorear temperatura |

### 13.4 Buenas pr?cticas y sanitizaci?n

- **ESD y energ?a:** desconectar, descargar est?tica, usar pulsera si disponible.
- **Una variable a la vez:** cada cambio debe tener resultado observado.
- **Evidencia con nombre consistente:** `AAAAMMDD_HHMM_EQUIPO_tipo.txt`.
- **Sanitizar reportes:** eliminar claves, licencias, datos personales y rutas sensibles antes de compartir.
- **Separar evidencia de conclusiones:** primero datos observados, luego hip?tesis y acci?n.


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Hardware](./img/infografia_sintesis_analitica_hardware.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.2 | 2026-12-03 | Integraci?n de evidencia de laboratorio 03_LAB_TECNICO (sanitizada): captura de evidencia, flujo de diagn?stico, inventario/reporte y buenas pr?cticas. |
| 1.1 | 2026-12-03 | Mejora did?ctica: diagramas SVG de flujo del computador y diagn?stico b?sico, bloques de lectura/uso/error com?n y normalizaci?n de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

> **Nota de mantenimiento y origen:** Este manual forma parte de la síntesis documental de SINTESIS. El contenido técnico se preserva y se actualiza con trazabilidad respecto a su origen en `\\192.168.0.10\server-pen\ARCHIVOS-LAB\ESTUDIOS`. Ante cambios sustantivos, registrar una nueva versión en esta tabla.
