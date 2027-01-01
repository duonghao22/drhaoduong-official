@echo off
chcp 65001 >nul
title DONG BO 1 CHAM — HE SINH THAI DRHAODUONG (0 DONG)
echo =====================================================================
echo   DONG BO 1 CHAM DU AN & KY NANG DOC BAN — TAC GIA: DRHAODUONG
echo   Cong thong tin: drhaoduong.com
echo =====================================================================
echo.

set "ROOT_DIR=C:\DRHAODUONG_GUMROAD_FACTORY"
set "SKILL_DIR=%ROOT_DIR%\.agent\skills\drhaoduong-doc-ban-toan-nang"

if not exist "%ROOT_DIR%" mkdir "%ROOT_DIR%"
if not exist "%SKILL_DIR%" mkdir "%SKILL_DIR%"

echo [1/4] Dong bo kho GitHub ca nhan (duonghao22)...
cd /d "%ROOT_DIR%"
if exist ".git" (
    git pull --rebase
) else (
    echo     - Neu chua clone kho chinh, chay lenh:
    echo       git clone https://github.com/duonghao22/duonghao22.github.io.git "%ROOT_DIR%\duonghao22.github.io"
    echo       git clone https://github.com/duonghao22/drhaoduong-vip-gate.git "%ROOT_DIR%\drhaoduong-vip-gate"
)

echo [2/4] Cap nhat SKILL.md chuan Google Antigravity...
if exist "%ROOT_DIR%\KY_NANG_DOC_BAN_TOAN_NANG_DRHAODUONG.md" (
    copy /Y "%ROOT_DIR%\KY_NANG_DOC_BAN_TOAN_NANG_DRHAODUONG.md" "%SKILL_DIR%\SKILL.md" >nul
    echo     - Da dong bo SKILL.md thanh cong.
)

echo [3/4] Dang ky lich chay tu dong 03:00 sang (DRHAODUONG_AUTOPILOT_03AM)...
schtasks /Create /F /SC DAILY /ST 03:00 /TN "DRHAODUONG_AUTOPILOT_03AM" /TR "python \"%ROOT_DIR%\SCRIPTS\ai_router.py\"" >nul 2>&1
if %errorlevel%==0 (
    echo     - Da dang ky Windows Task Scheduler: DRHAODUONG_AUTOPILOT_03AM (03:00 hang ngay).
) else (
    echo     - Can chay file .bat bang quyen Administrator de dang ky Task Scheduler (neu chua co).
)

echo [4/4] Mo Bang Ban Giao 1 Cham...
if exist "%ROOT_DIR%\BAN_GIAO_CHO_SEP_1_CHAM.html" (
    start "" "%ROOT_DIR%\BAN_GIAO_CHO_SEP_1_CHAM.html"
)

echo.
echo HOAN TAT DONG BO 1 CHAM — DRHAODUONG.
pause
