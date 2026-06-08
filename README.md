# RAG-QA-System

基于本地大模型的知识库问答系统，使用Ollama、LangChain和Streamlit构建。

## 项目简介

这是一个完整的RAG（检索增强生成）问答系统，支持PDF和DOCX文档上传，自动构建本地知识库，并通过大模型进行智能问答。

## 环境要求与安装步骤

### 1. Python环境
- Python 3.9 或更高版本

### 2. 安装依赖
```bash
pip install -r requirements.txt
```

### 3. 安装Ollama
1. 访问 https://ollama.com 下载并安装Ollama
2. 启动Ollama服务

### 4. 下载模型
```bash
# 下载大模型（二选一）
ollama pull deepseek-r1:7b
# 或
ollama pull qwen2:7b

# 下载嵌入模型
ollama pull nomic-embed-text
```

## 使用说明

### 运行Web应用
```bash
streamlit run app.py
```

### 使用步骤
1. 在左侧侧边栏上传PDF或DOCX文档
2. 点击"构建知识库"按钮处理文档
3. 在下方输入框中输入问题进行提问
4. 查看回答和参考文档

### 命令行版本
```bash
# 先将文档放入docs文件夹
python knowledge_base.py
python rag_qa_cli.py
```

## 关键技术点说明

### RAG流程
1. **文档加载**：支持PDF和DOCX格式
2. **文本分割**：使用RecursiveCharacterTextSplitter，chunk_size=1000，chunk_overlap=200
3. **向量化存储**：使用OllamaEmbeddings和Chroma向量数据库
4. **相似性检索**：返回最相关的3个文本块
5. **问答生成**：结合检索结果和大模型生成回答

### 所用模型
- 大语言模型：deepseek-r1:7b（或qwen2:7b）
- 嵌入模型：nomic-embed-text

### 系统提示词
```
你是一个专业的问答助手。请基于提供的参考文档来回答问题。
如果文档中没有相关信息，请明确说"文档中未找到相关答案"。
请不要编造或猜测答案。
```

## 项目结构

```
.
├── app.py                 # Streamlit Web应用
├── rag_qa_cli.py          # 命令行版问答系统
├── knowledge_base.py      # 知识库管理模块
├── test_ollama.py         # Ollama连接测试
├── requirements.txt       # 依赖包列表
├── build.spec            # PyInstaller配置
├── build.bat             # Windows打包脚本
├── docs/                 # 文档文件夹
└── chroma_db/            # 向量数据库（自动生成）
```

## 打包为可执行文件

### Windows
```bash
# 方式1：使用提供的脚本
build.bat

# 方式2：手动打包
pyinstaller --onefile --name="RAG_QA_System" app.py
```

打包后的可执行文件位于`dist`文件夹中。

## 已知问题与改进方向

- 可支持更多文档格式（txt、md等）
- 可添加文档预览功能
- 可优化检索精度和回答质量
- 可添加批量文档处理进度显示

## AI使用日志

### 主要AI辅助内容
1. 项目整体架构设计
2. LangChain RAG链实现
3. Streamlit界面开发
4. 代码优化和调试

### 提问记录
- "如何使用LangChain构建RAG系统？"
- "Streamlit如何实现会话记忆？"
- "Chroma向量数据库如何持久化？"
- "如何使用PyInstaller打包Streamlit应用？"

---

**注意**：使用前请确保Ollama服务正在运行，且已下载所需模型。
