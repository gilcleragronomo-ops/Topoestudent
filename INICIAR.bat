@echo off
chcp 65001 >nul
title Topoestudent
cd /d "%~dp0"

rem --- acha o Python: primeiro o lançador "py", depois "python" ---
set "PY="
where py >nul 2>nul && set "PY=py -3"
if not defined PY (
    where python >nul 2>nul && set "PY=python"
)
if not defined PY (
    echo.
    echo Python nao encontrado.
    echo Instale em https://www.python.org/downloads/ marcando
    echo "Add python.exe to PATH" e rode este arquivo de novo.
    echo.
    pause
    exit /b 1
)

rem --- prepara o ambiente do curso na primeira vez ---
if not exist ".venv\Scripts\python.exe" (
    echo Preparando o ambiente do curso, so na primeira vez...
    %PY% -m venv .venv || goto erro
    ".venv\Scripts\python.exe" -m pip install --quiet --upgrade pip
    ".venv\Scripts\python.exe" -m pip install --quiet -r requirements.txt || goto erro
)
set "VPY=.venv\Scripts\python.exe"

:menu
cls
echo ==================================================
echo   Topoestudent - Topografia e Geo para Iniciantes
echo ==================================================
echo   1 - Converter coordenadas para UTM (modulo 01)
echo   2 - Area no UTM x SGL e precisao dos vertices (modulo 03)
echo   3 - Medir o DAP na nuvem de pontos (modulo 05)
echo   4 - Recriar os dados de exemplo
echo   0 - Sair
echo ==================================================
set "OP="
set /p OP=Escolha uma opcao: 
if "%OP%"=="1" "%VPY%" scripts\01_converter_utm.py & pause & goto menu
if "%OP%"=="2" "%VPY%" scripts\02_area_utm_vs_sgl.py & pause & goto menu
if "%OP%"=="3" "%VPY%" scripts\03_dap_nuvem_de_pontos.py & pause & goto menu
if "%OP%"=="4" "%VPY%" scripts\gerar_dados_exemplo.py & pause & goto menu
if "%OP%"=="0" exit /b 0
goto menu

:erro
echo.
echo Algo deu errado ao preparar o ambiente. Confira sua internet
echo e rode de novo. Se continuar, apague a pasta .venv e tente outra vez.
pause
exit /b 1
