@echo off
echo ========================================
echo 启动 RAG 问答系统 命令行版本
echo ========================================
echo.
echo 请确保已将文档放入 docs 文件夹
echo 请确保已安装 Ollama 并下载所需模型
echo.
echo 第一步：构建知识库
python knowledge_base.py
echo.
echo 第二步：启动问答系统
python rag_qa_cli.py
pause
