@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
 echo Hay cai Python va thu vien theo README.md truoc.
 pause
 exit /b 1
)
".venv\Scripts\python.exe" app.py
pause
