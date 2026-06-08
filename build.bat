@echo off
echo ========================================
echo RAG问答系统 - PyInstaller打包脚本
echo ========================================
echo.

echo 正在检查依赖...
pip install -r requirements.txt

echo.
echo 正在打包应用...
pyinstaller --onefile --windowed --name="RAG_QA_System" --add-data "app.py;." app.py

echo.
echo 打包完成！可执行文件位于 dist 文件夹中。
echo 注意：运行前请确保Ollama已安装并运行，且已下载所需模型。
pause
