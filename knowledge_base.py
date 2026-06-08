import os
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings


class KnowledgeBase:
    def __init__(self, persist_directory="./chroma_db", model_name="nomic-embed-text"):
        self.persist_directory = persist_directory
        self.embeddings = OllamaEmbeddings(model=model_name)
        self.vectorstore = None
        self._load_or_create_db()

    def _load_or_create_db(self):
        if os.path.exists(self.persist_directory):
            self.vectorstore = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )
        else:
            self.vectorstore = Chroma(
                persist_directory=self.persist_directory,
                embedding_function=self.embeddings
            )

    def load_documents(self, folder_path):
        documents = []
        for filename in os.listdir(folder_path):
            file_path = os.path.join(folder_path, filename)
            if filename.endswith('.pdf'):
                loader = PyPDFLoader(file_path)
                documents.extend(loader.load())
            elif filename.endswith('.docx'):
                loader = Docx2txtLoader(file_path)
                documents.extend(loader.load())
            elif filename.endswith('.txt'):
                loader = TextLoader(file_path, encoding='utf-8')
                documents.extend(loader.load())
        return documents

    def split_documents(self, documents, chunk_size=1000, chunk_overlap=200):
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len
        )
        return text_splitter.split_documents(documents)

    def add_documents(self, documents):
        splits = self.split_documents(documents)
        self.vectorstore.add_documents(splits)
        self.vectorstore.persist()
        return len(splits)

    def add_from_folder(self, folder_path):
        documents = self.load_documents(folder_path)
        if not documents:
            return 0
        return self.add_documents(documents)

    def similarity_search(self, query, k=3):
        return self.vectorstore.similarity_search(query, k=k)

    def get_retriever(self, k=3):
        return self.vectorstore.as_retriever(search_kwargs={"k": k})

    def get_document_count(self):
        return len(self.vectorstore.get()['documents'])


def main():
    kb = KnowledgeBase()
    
    print("正在从docs文件夹加载文档...")
    count = kb.add_from_folder("./docs")
    print(f"已添加 {count} 个文本块到知识库")
    
    print("\n测试检索功能...")
    query = "什么是自然语言处理？"
    results = kb.similarity_search(query)
    print(f"\n查询：{query}")
    print("\n检索到的相关文本块：")
    for i, doc in enumerate(results, 1):
        print(f"\n--- 结果 {i} ---")
        print(doc.page_content[:200] + "...")


if __name__ == "__main__":
    main()
