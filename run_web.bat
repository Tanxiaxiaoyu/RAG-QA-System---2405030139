@echo off
echo ========================================
echo 启动 RAG 问答系统 Web 界面
echo ========================================
echo.
echo 请确保已安装 Ollama 并下载所需模型：
echo   ollama pull deepseek-r1:7b
echo   ollama pull nomic-embed-text
echo.
echo 正在启动...
streamlit run app.py
pause
