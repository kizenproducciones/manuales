@echo off
chcp 65001 >nul
echo ==========================================
echo   CHULETA GIT - COMANDOS BASICOS
echo ==========================================
echo.
echo [CONFIGURACION]
echo   git config --global user.name "Tu Nombre"
echo   git config --global user.email "tu@email"
echo   git config -l
echo.
echo [INICIAR]
echo   git init
echo   git clone ^<url^>
echo.
echo [FLUJO BASICO]
echo   git status
echo   git add .
echo   git commit -m "mensaje"
echo   git log --oneline --graph --all
echo.
echo [RAMAS]
echo   git branch
echo   git switch -c feature/mi-rama
echo   git switch main
echo   git merge feature/mi-rama
echo.
echo [REMOTO]
echo   git remote -v
echo   git pull
echo   git push -u origin feature/mi-rama
echo.
echo [DESHACER / RECUPERAR]
echo   git restore archivo
echo   git restore --staged archivo
echo   git revert ^<hash^>
echo   git reflog
echo.
echo [STASH]
echo   git stash push -m "WIP"
echo   git stash pop
echo.
pause