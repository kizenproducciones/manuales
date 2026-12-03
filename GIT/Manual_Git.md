# Manual de Git y GitHub

> **Descripción:** Manual normalizado con formato profesional para consulta y mantenimiento.
>
> **Metadatos**
> - Versión: 1.0
> - Fecha: 2026-12-03
> - Estado: Vigente
> - Origen de datos: `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`

## Ficha del documento

| Campo | Detalle |
|---|---|
| Audiencia | Estudiantes, técnicos y desarrolladores |
| Alcance | Contenido del manual y sus ejemplos asociados en la carpeta del área |
| Prerrequisitos | Conocimientos base del tema tratado en el manual |
| Cómo usar este manual | Revisar la ficha, seguir el índice y consultar las secciones técnicas según necesidad |


> Síntesis didáctica regenerada desde fuentes originales del material de estudio.  
> Formato: Markdown UTF-8 limpio.

## Índice

1. [Conceptos clave](#1-conceptos-clave)
2. [Instalación y configuración inicial](#2-instalación-y-configuración-inicial)
3. [Crear o clonar repositorios](#3-crear-o-clonar-repositorios)
4. [Flujo básico: estado, staging, commit e historial](#4-flujo-básico-estado-staging-commit-e-historial)
5. [Ramas y cambio de contexto](#5-ramas-y-cambio-de-contexto)
6. [Integración de cambios: merge, rebase y conflictos](#6-integración-de-cambios-merge-rebase-y-conflictos)
7. [Trabajo remoto y colaboración en GitHub](#7-trabajo-remoto-y-colaboración-en-github)
8. [.gitignore y archivos no deseados](#8-gitignore-y-archivos-no-deseados)
9. [Deshacer cambios y recuperación](#9-deshacer-cambios-y-recuperación)
10. [Buenas prácticas](#10-buenas-prácticas)
11. [Comandos útiles / chuleta rápida](#11-comandos-útiles--chuleta-rápida)
12. [Referencias de las fuentes](#12-referencias-de-las-fuentes)

---

## 1. Conceptos clave

![Flujo básico de Git](./img/flujo_git_basico.svg)

*Cómo leer el diagrama: los archivos pasan de tu carpeta de trabajo a staging, luego al commit local y finalmente al remoto.*

- **Para qué sirve:** entender el estado de los cambios antes de confirmar o subir.
- **Cuándo usarlo:** en cada ciclo de trabajo diario con Git.
- **Error común:** confundir `add`, `commit` y `push`.

| Concepto | Significado |
|---|---|
| **Git** | Sistema de control de versiones distribuido. Registra el historial de cambios de un proyecto. |
| **GitHub / GitLab / Bitbucket** | Plataformas remotas para alojar repositorios y colaborar. |
| **Repositorio** | Proyecto gestionado por Git, con su historial y metadatos. |
| **Working directory** | Archivos actuales en la carpeta de trabajo. |
| **Staging area (index)** | Zona intermedia donde se preparan los cambios antes de confirmarlos. |
| **Commit** | Registro/snapshot de cambios con mensaje descriptivo. |
| **Branch (rama)** | Línea de trabajo independiente para desarrollar sin afectar la rama principal. |
| **`HEAD`** | Referencia al commit o rama actual. |
| **Remote** | Repositorio remoto; por convención el principal se llama `origin`. |
| **Pull Request (PR)** | Solicitud para revisar y fusionar cambios en una plataforma como GitHub. |

### Flujo mental

![Ramas y merge](./img/ramas_merge.svg)

*Cómo leer el diagrama: la rama feature nace desde main, recibe commits y se integra mediante merge/PR.*

- **Para qué sirve:** trabajar en paralelo sin romper la rama principal.
- **Cuándo usarlo:** para cada nueva función, corrección o experimento.
- **Error común:** no resolver conflictos con cuidado o no probar antes del merge.

```text
Working Directory -> git add -> Staging Area -> git commit -> Repositorio local -> git push -> Remoto
```

---

## 2. Instalación y configuración inicial

### 2.1 Verificar instalación

```bash
git -v
git --version
```

### 2.2 Configuración global (una vez por equipo)

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
git config --global credential.helper cache
git config --global core.autocrlf true   # recomendado en Windows
git config -l                            # ver configuración activa
```

### 2.3 Configuración por repositorio

Omite `--global` para aplicar la configuración solo al repositorio actual:

```bash
git config user.name "NombreProyecto"
git config user.email "correo@ejemplo.com"
```

### 2.4 Notas prácticas

- Si Git no puede detectar la identidad al hacer commit, mostrará un error pidiendo `user.name` y `user.email`.
- `core.autocrlf true` ayuda a manejar saltos de línea en Windows.
- `credential.helper cache` evita ingresar credenciales repetidamente durante un tiempo.

---

## 3. Crear o clonar repositorios

### 3.1 Proyecto nuevo (local)

```bash
mkdir mi-proyecto
cd mi-proyecto
git init
```

`git init` crea la carpeta oculta `.git/`, donde Git guarda historial y metadatos. No debe editarse manualmente.

### 3.2 Clonar proyecto existente (remoto)

```bash
git clone <URL_REPO>
cd nombre-proyecto
```

### 3.3 Estado inicial

```bash
git status
```

Permite verificar si hay archivos sin seguimiento, cambios preparados o si la rama está limpia.

---

## 4. Flujo básico: estado, staging, commit e historial

### 4.1 Ver estado

```bash
git status
git status -s      # formato compacto
```

### 4.2 Preparar cambios (staging)

```bash
git add archivo.txt      # agrega un archivo específico
git add .                # agrega todos los cambios nuevos/modificados
git add -p               # agrega cambios por parches (selectivo)
```

### 4.3 Confirmar cambios (commit)

```bash
git commit -m "feat: descripción clara del cambio"
git commit -am "fix: corrige validación"   # agrega y commitea archivos ya rastreados
git commit --amend                         # modifica el último commit (con cuidado)
```

> Usa `git commit --amend` solo cuando el commit aún no fue compartido o cuando sepas el impacto.

### 4.4 Ver historial y diferencias

```bash
git log
git log --oneline
git log --oneline --graph --all
git log -p
git show
git show <hash_commit>
git diff                  # diferencias no preparadas
git diff --staged         # diferencias preparadas vs último commit
```

### 4.5 Flujo mínimo recomendado

```bash
git status
git add .
git commit -m "mensaje descriptivo"
git status
```

---

## 5. Ramas y cambio de contexto

Las ramas permiten trabajar en funcionalidades, correcciones o documentación sin afectar la rama principal hasta integrar los cambios.

### 5.1 Comandos principales

```bash
git branch                       # lista ramas locales
git branch nueva-rama            # crea una rama
git switch -c feature/nombre     # crea y cambia a la nueva rama
git switch nombre-rama           # cambia a una rama existente
git switch main                  # cambia a main
git switch -                     # vuelve a la rama anterior
git branch -d feature/nombre     # elimina rama local ya fusionada
git push origin --delete feature/nombre  # elimina rama remota
```

### 5.2 Nomenclatura recomendada

| Tipo | Prefijo | Ejemplo |
|---|---|---|
| Funcionalidad | `feature/` | `feature/login-validacion` |
| Corrección | `fix/` | `fix/division-por-cero` |
| Corrección urgente | `hotfix/` | `hotfix/crash-produccion` |
| Documentación | `docs/` | `docs/manual-git` |
| Refactorización | `refactor/` | `refactor/controlador-home` |

### 5.3 Reglas prácticas de nombrado

- Usar minúsculas.
- Separar palabras con guion medio (`-`).
- Usar barra (`/`) para separar categoría y descripción.
- Mantener nombres cortos y descriptivos.

### 5.4 Regla de oro en colaboración

Nadie integra cambios directamente a `main` sin revisión o sin el flujo acordado por el equipo. Trabajar en ramas de funcionalidad reduce conflictos y facilita la revisión.

---

## 6. Integración de cambios: merge, rebase y conflictos

### 6.1 Merge (fusión)

Integra el historial de otra rama en la rama actual. Es simple y conserva el historial tal como ocurrió.

```bash
git switch main
git merge feature/nombre
```

### 6.2 Rebase

Reaplica commits sobre otra base para obtener un historial más lineal. Reescribe historial, por lo que debe usarse con cuidado.

```bash
git switch feature/nombre
git rebase main
git rebase --continue   # después de resolver conflictos
git rebase --abort      # cancela el rebase
```

### 6.3 ¿Cuándo usar cada uno?

| Criterio | Merge | Rebase |
|---|---|---|
| Historial | Conserva bifurcaciones | Más lineal |
| Seguridad en ramas compartidas | Más seguro | Riesgoso si ya se publicó |
| Uso típico | Integrar PR/rama a main | Limpiar historial local antes de compartir |

### 6.4 Resolución de conflictos

Los conflictos ocurren cuando Git no puede combinar cambios automáticamente.

1. Edita los archivos conflictivos y elimina los marcadores `<<<<<<<`, `=======`, `>>>>>>>`.
2. Verifica que el código/contenido final sea correcto.
3. Marca los archivos como resueltos:

```bash
git add archivo-conflicto
```

4. Completa la operación:

```bash
git commit        # si estabas en merge
# o
git rebase --continue   # si estabas en rebase
```

---

## 7. Trabajo remoto y colaboración en GitHub

### 7.1 Remotos

```bash
git remote -v                  # ver remotos configurados
git remote add origin <URL>    # agregar remoto
```

### 7.2 Sincronización básica

```bash
git fetch                      # descarga cambios remotos sin fusionar
git pull                       # descarga y fusiona cambios remotos
git push -u origin nombre-rama # primera vez: sube rama y establece upstream
git push                       # sube cambios a la rama remota vinculada
```

### 7.3 Flujo colaborativo típico (GitHub)

1. **Crear/clonar repositorio**: una persona crea el repo en GitHub; el resto lo clona.
2. **Crear ramas por tarea**: cada integrante trabaja en su rama (`feature/...`, `fix/...`).
3. **Desarrollar y confirmar**: hacer commits pequeños y descriptivos.
4. **Subir la rama**: `git push -u origin feature/...`.
5. **Abrir Pull Request**: solicitar revisión e integración a `main`.
6. **Revisar y fusionar**: resolver observaciones y hacer merge en GitHub.
7. **Actualizar localmente**: todos ejecutan `git pull` sobre `main`.

### 7.4 Ejemplo de distribución de trabajo

```text
main
 ├── feature/ignacio-inputs   -> validaciones y entrada de datos
 └── feature/jorge-outputs    -> proceso, salida y main
```

Flujo sugerido:
- Integrar primero la rama que define interfaces/datos necesarios.
- El segundo integrante actualiza su rama/local con `git pull` o merge desde `main`.
- Conectar componentes, probar y recién entonces fusionar.

### 7.5 Git en Visual Studio / VS Code

- **Visual Studio**: menú `Git` para crear/clonar repositorio, crear ramas, hacer commit, push/pull y gestionar cambios.
- **VS Code**: vista de Control de código fuente, terminal integrada y soporte para `core.editor "code --wait"`.
- Antes del primer commit en un proyecto nuevo, conviene crear `.gitignore` para evitar subir artefactos de compilación o archivos temporales.

### 7.6 Buenas prácticas con Pull Requests

- Un PR debe tener un objetivo claro.
- Incluir descripción, contexto y forma de probar.
- Revisar diferencias antes de fusionar.
- Evitar PRs gigantes cuando se pueden dividir.

---

## 8. .gitignore y archivos no deseados

El archivo `.gitignore` indica a Git qué archivos o carpetas no debe rastrear.

### 8.1 Sintaxis básica

```gitignore
# Comentario
nombrearchivo.txt      # ignora ese archivo en cualquier directorio
/nombrearchivo.txt     # ignora solo en la raíz
directorio/            # ignora un directorio completo
*.log                  # ignora por patrón/extensión
```

### 8.2 Ejemplos comunes

```gitignore
# Dependencias / builds
node_modules/
dist/
build/
bin/
obj/

# Entornos y configuración local
.env
.env.local

# IDE / sistema
.vscode/
.vs/
.DS_Store
Thumbs.db
```

### 8.3 Dejar de rastrear un archivo ya commiteado

Si un archivo ya fue agregado al repositorio, añadirlo a `.gitignore` no basta:

```bash
git rm --cached <nombre_del_archivo>
git commit -m "chore: deja de rastrear <nombre_del_archivo>"
```

Esto lo quita del índice de Git sin borrarlo del disco.

---

## 9. Deshacer cambios y recuperación

> **Precaución:** algunos comandos reescriben historial o descartan cambios. Antes de usarlos, revisa `git status` y `git log --oneline`.

### 9.1 Descartar cambios en el working directory

```bash
git restore archivo.txt
# Alternativa antigua:
git checkout -- archivo.txt
```

### 9.2 Quitar cambios del staging (sin perderlos del working directory)

```bash
git restore --staged archivo.txt
```

### 9.3 Volver un archivo a una versión anterior

```bash
git restore --source=<hash_commit> ruta/del/archivo
# Alternativa antigua:
git checkout <hash_commit> -- ruta/del/archivo
```

### 9.4 Revertir commits compartidos (seguro)

`git revert` crea un nuevo commit que deshace otro commit, sin reescribir historial.

```bash
git revert HEAD
git revert <hash_commit>
git revert <hash_commit> -m "Revert: descripción"
```

**Regla de oro:** si el commit ya fue subido/compartido, prefiere `revert`.

### 9.5 Reset (cuidado)

`git reset` mueve la referencia de la rama. Úsalo principalmente en commits locales no compartidos.

```bash
git reset --soft HEAD~1    # deshace commit; mantiene cambios en staging
git reset --mixed HEAD~1   # deshace commit; mantiene cambios en working directory (default)
git reset --hard HEAD~1    # deshace commit y descarta cambios (destructivo)
```

### 9.6 Stash: guardar cambios temporales

```bash
git stash push -m "WIP: descripción"
git stash list
git stash pop        # aplica y elimina el stash
git stash apply      # aplica sin eliminarlo
```

Útil cuando necesitas cambiar de rama o atender algo urgente sin commitear trabajo incompleto.

### 9.7 Reflog y cherry-pick

```bash
git reflog                     # historial de movimientos de HEAD; útil para recuperar referencias
git cherry-pick <hash_commit>  # aplica un commit específico sobre la rama actual
```

- `reflog` es una herramienta de rescate ante resets, amend o movimientos de HEAD.
- `cherry-pick` debe usarse con criterio: copia cambios como nuevo commit.

### 9.8 Advertencia importante

Evita `git push -f` sobre ramas compartidas salvo coordinación explícita del equipo, porque puede borrar o reescribir historial remoto.

---

## 10. Buenas prácticas

- **Commits pequeños y atómicos**: un commit, una intención clara.
- **Mensajes descriptivos**: preferir `feat:`, `fix:`, `docs:`, `refactor:` cuando el equipo lo use.
- **Hacer `pull`/`fetch` antes de empezar**: reduce conflictos.
- **Trabajar en ramas**: no desarrollar todo directamente en `main`.
- **Revisar antes de commitear**: `git status` y `git diff`.
- **No subir artefactos generados**: usar `.gitignore` desde el inicio.
- **No reescribir historial compartido**: preferir `revert` sobre `reset` en commits publicados.
- **Probar antes de integrar**: ejecutar/tests/build según el proyecto.
- **Resolver conflictos con cuidado**: entender ambos lados antes de aceptar cambios.
- **Documentar decisiones de colaboración**: convenciones de ramas, PRs y revisiones.

---

## 11. Comandos útiles / chuleta rápida

### Configuración

```bash
git config -l
git config --global user.name "Tu Nombre"
git config --global user.email "tu.email@ejemplo.com"
```

### Inicio y estado

```bash
git init
git clone <URL_REPO>
git status
git status -s
```

### Flujo diario

```bash
git pull
git switch -c feature/mi-cambio
# ... editar archivos ...
git add .
git commit -m "feat: describe el cambio"
git push -u origin feature/mi-cambio
```

### Historial e inspección

```bash
git log --oneline --graph --all
git show <hash>
git diff
git diff --staged
git reflog
```

### Ramas e integración

```bash
git branch
git switch main
git merge feature/mi-cambio
git rebase main
git cherry-pick <hash>
```

### Recuperación

```bash
git restore <archivo>
git restore --staged <archivo>
git revert <hash>
git reset --soft HEAD~1
git stash push -m "WIP"
git stash pop
```

### Remotos

```bash
git remote -v
git fetch
git pull
git push
git push origin --delete <rama>
```

---

## 12. Referencias de las fuentes

Fuentes originales inspeccionadas para esta regeneración:

- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python\Material_y_Practicas_Git\manualGit-javv.txt`
- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python\Material_y_Practicas_Git\Respaldos_Manuales_Git\manual-sintesis-git-javv.txt`
- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 1- ANA-ABP-COM-ALG-MAT-DES\Algoritmos_y_Programacion_Python\Material_y_Practicas_Git\Respaldos_Manuales_Git\ALG-manual-git-jacc-final.txt`
- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 2 - MATAP-MOD-ANA2-ING-PRG\Interfaz_y_Diseno_Web\Proyecto_Interfaz_Repositorio_Git\git.txt`
- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 4-TNT-CSOF-MET-MED-CUL\CSOFT\Material_Estudio_Git_y_CSOFT_Raiz\Codigo_y_Ejemplos\CSOF\aprendiendoGITHUB\aprendeGITHUB.txt`
- `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS\02_SEMESTRES\SEMESTRE 4-TNT-CSOF-MET-MED-CUL\CSOFT\Material_Estudio_Git_y_CSOFT_Raiz\Codigo_y_Ejemplos\CSOF\aprendiendoGITHUB\guia.txt`

Referencia de cobertura (no copiada por daño de codificación previo):

- `C:\desarrollo\SINTESIS\GIT\Manual_Git.md` (versión anterior, usada solo para verificar cobertura de temas).


## Infografía de síntesis analítica

![Infografía de síntesis analítica: Git y Control de Versiones](./img/infografia_sintesis_analitica_git.svg)

*Infografía didáctica de síntesis analítica: contexto, constantes, variables, relaciones, funciones, procesos, resultados y tests/pruebas.*


## Control de cambios

| Versión | Fecha | Descripción |
|---|---|---|
| 1.1 | 2026-12-03 | Mejora didáctica: diagramas SVG de flujo Git y ramas/merge, bloques de lectura/uso/error común y normalización de imagen final a Markdown. |
| 1.0 | 2026-12-03 | Normalización profesional y trazabilidad de origen. |

## Nota de mantenimiento y origen

- **Origen de datos:** `\\192.168.0.10\\server-pen\\ARCHIVOS-LAB\\ESTUDIOS`.
- Mantener este manual actualizado cuando cambien los materiales fuente o los procedimientos técnicos.
- Preservar la trazabilidad de rutas, ejemplos y referencias del área correspondiente.
