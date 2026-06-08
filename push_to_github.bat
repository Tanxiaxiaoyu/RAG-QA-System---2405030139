@echo off
setlocal

echo ========================================
echo 推送代码到GitHub仓库
echo ========================================
echo.

cd /d "c:\Users\Administrator\Documents\trae_projects\1"

echo 1. 检查Git版本...
git --version
if %errorlevel% neq 0 (
    echo Git未找到，请确保Git已安装并添加到系统路径
    pause
    exit /b 1
)

echo.
echo 2. 初始化Git仓库...
git init

echo.
echo 3. 添加所有文件...
git add .

echo.
echo 4. 提交代码...
git commit -m "Initial commit: RAG问答系统完整代码"

echo.
echo 5. 添加远程仓库...
git remote add origin https://github.com/Tanxiaxiaoyu/RAG-QA-System---2405030139.git

echo.
echo 6. 推送代码...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo 推送成功！
    echo 请访问：https://github.com/Tanxiaxiaoyu/RAG-QA-System---2405030139
) else (
    echo.
    echo 推送失败，请检查错误信息
)

pause
