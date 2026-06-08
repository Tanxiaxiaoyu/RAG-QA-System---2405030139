from langchain_community.llms import Ollama
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from knowledge_base import KnowledgeBase


class RAGQASystem:
    def __init__(self, model_name="deepseek-r1:7b", embedding_model="nomic-embed-text"):
        self.kb = KnowledgeBase(model_name=embedding_model)
        self.llm = Ollama(model=model_name)
        self.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )
        
        system_prompt = """你是一个专业的问答助手。请基于提供的参考文档来回答问题。
如果文档中没有相关信息，请明确说"文档中未找到相关答案"。
请不要编造或猜测答案。

参考文档：
{context}

问题：{question}
"""
        
        self.qa_prompt = PromptTemplate(
            template=system_prompt,
            input_variables=["context", "question"]
        )
        
        self.qa_chain = ConversationalRetrievalChain.from_llm(
            llm=self.llm,
            retriever=self.kb.get_retriever(k=3),
            memory=self.memory,
            combine_docs_chain_kwargs={"prompt": self.qa_prompt},
            return_source_documents=True
        )
    
    def ask(self, question):
        result = self.qa_chain.invoke({"question": question})
        return {
            "answer": result["answer"],
            "source_documents": result["source_documents"]
        }
    
    def clear_history(self):
        self.memory.clear()


def main():
    print("=" * 50)
    print("RAG问答系统 - 命令行版本")
    print("=" * 50)
    
    print("\n正在初始化系统...")
    rag_system = RAGQASystem()
    
    print(f"\n知识库状态：当前共有 {rag_system.kb.get_document_count()} 个文本块")
    
    print("\n请输入你的问题（输入'quit'退出，输入'clear'清除对话历史）：")
    
    while True:
        question = input("\n> ").strip()
        
        if question.lower() == 'quit':
            print("再见！")
            break
        elif question.lower() == 'clear':
            rag_system.clear_history()
            print("对话历史已清除。")
            continue
        elif not question:
            continue
        
        print("\n正在思考...")
        result = rag_system.ask(question)
        
        print("\n回答：")
        print("-" * 50)
        print(result["answer"])
        print("-" * 50)
        
        print("\n参考文档片段：")
        for i, doc in enumerate(result["source_documents"], 1):
            print(f"\n[{i}] {doc.page_content[:150]}...")


if __name__ == "__main__":
    main()
