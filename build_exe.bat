@echo off
chcp 65001 >nul
cd /d "%~dp0"
taskkill /f /im NekoTick.exe >nul 2>&1
echo [1/2] Kiem tra / cai dat PyInstaller, pywebview, pystray, pillow va mutagen...
python -m pip install --upgrade pyinstaller pywebview pystray pillow mutagen
echo [2/2] Dang dong goi NekoTick.exe...
python -m PyInstaller ^
  --noconfirm ^
  --clean ^
  --windowed ^
  --noupx ^
  --name "NekoTick" ^
  --icon "liquid_ui\neko-tick.ico" ^
  --version-file "version_info.txt" ^
  --add-data "liquid_ui;liquid_ui" ^
  --hidden-import "pystray._win32" ^
  --hidden-import "webview.platforms.edgechromium" ^
  --hidden-import "mutagen" ^
  study_helper_liquid.py
if errorlevel 1 goto loi
set "ISCC=%ProgramFiles(x86)%\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%ProgramFiles%\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" set "ISCC=%LocalAppData%\Programs\Inno Setup 6\ISCC.exe"
if not exist "%ISCC%" (echo Chua cai Inno Setup 6, moi chi co file exe. & pause & exit /b 1)
echo Dang tao file Setup...
"%ISCC%" NekoTick.iss
if errorlevel 1 goto loi
echo.
echo XONG: exe trong dist\NekoTick, setup trong dist_setup
pause
exit /b 0
:loi
echo BUILD LOI, chup man hinh gui lai.
pause
exit /b 1
