from langchain_community.llms import Ollama


def test_ollama_connection():
    try:
        llm = Ollama(model="deepseek-r1:7b")
        print("正在测试Ollama连接...")
        response = llm.invoke("你好，请用一句话介绍自己。")
        print("测试成功！Ollama返回结果：")
        print(response)
        return True
    except Exception as e:
        print(f"测试失败！错误信息：{e}")
        print("\n请确保：")
        print("1. Ollama已安装并运行")
        print("2. 已下载模型：ollama pull deepseek-r1:7b 或 ollama pull qwen2:7b")
        return False


if __name__ == "__main__":
    test_ollama_connection()
