# Flujo colaborativo Git/GitHub

## 1. Preparación
```bash
git clone <url-repo>
cd repo
git checkout main
git pull
```

## 2. Crear rama de trabajo
```bash
git switch -c feature/mi-tarea
```

## 3. Desarrollar y commitear
```bash
git status
git add .
git commit -m "feat: describe el cambio"
```

## 4. Subir rama
```bash
git push -u origin feature/mi-tarea
```

## 5. Pull Request
- Abrir PR hacia `main`.
- Describir cambios, pruebas realizadas y riesgos.
- Responder revisión.

## 6. Después del merge
```bash
git switch main
git pull
git branch -d feature/mi-tarea
git push origin --delete feature/mi-tarea  # opcional
```