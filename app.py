import os
import tempfile
import streamlit as st
from langchain_community.llms import Ollama
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import PromptTemplate
from langchain_community.document_loaders import PyPDFLoader, Docx2txtLoader, TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import OllamaEmbeddings


def init_session_state():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    if "memory" not in st.session_state:
        st.session_state.memory = ConversationBufferMemory(
            memory_key="chat_history",
            return_messages=True,
            output_key="answer"
        )


def load_vectorstore():
    persist_directory = "./chroma_db"
    embeddings = OllamaEmbeddings(model="nomic-embed-text")
    if os.path.exists(persist_directory):
        return Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings
        )
    else:
        return Chroma(
            persist_directory=persist_directory,
            embedding_function=embeddings
        )


def process_uploaded_files(uploaded_files):
    documents = []
    for uploaded_file in uploaded_files:
        with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_file_path = tmp_file.name
        
        try:
            if uploaded_file.name.endswith('.pdf'):
                loader = PyPDFLoader(tmp_file_path)
                documents.extend(loader.load())
            elif uploaded_file.name.endswith('.docx'):
                loader = Docx2txtLoader(tmp_file_path)
                documents.extend(loader.load())
            elif uploaded_file.name.endswith('.txt'):
                loader = TextLoader(tmp_file_path, encoding='utf-8')
                documents.extend(loader.load())
        finally:
            os.unlink(tmp_file_path)
    
    return documents


def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200,
        length_function=len
    )
    return text_splitter.split_documents(documents)


def get_qa_chain(vectorstore):
    llm = Ollama(model="deepseek-r1:7b")
    
    system_prompt = """你是一个专业的问答助手。请基于提供的参考文档来回答问题。
如果文档中没有相关信息，请明确说"文档中未找到相关答案"。
请不要编造或猜测答案。

参考文档：
{context}

问题：{question}
"""
    
    qa_prompt = PromptTemplate(
        template=system_prompt,
        input_variables=["context", "question"]
    )
    
    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vectorstore.as_retriever(search_kwargs={"k": 3}),
        memory=st.session_state.memory,
        combine_docs_chain_kwargs={"prompt": qa_prompt},
        return_source_documents=True
    )
    
    return qa_chain


def main():
    st.set_page_config(
        page_title="RAG问答系统",
        page_icon="🤖",
        layout="wide"
    )
    
    init_session_state()
    
    st.title("🤖 RAG本地知识库问答系统")
    st.markdown("---")
    
    with st.sidebar:
        st.header("📚 知识库管理")
        
        uploaded_files = st.file_uploader(
            "上传PDF、DOCX或TXT文档",
            type=["pdf", "docx", "txt"],
            accept_multiple_files=True
        )
        
        if st.button("🔨 构建知识库", type="primary"):
            if uploaded_files:
                with st.spinner("正在处理文档..."):
                    if st.session_state.vectorstore is None:
                        st.session_state.vectorstore = load_vectorstore()
                    
                    documents = process_uploaded_files(uploaded_files)
                    if documents:
                        splits = split_documents(documents)
                        st.session_state.vectorstore.add_documents(splits)
                        st.session_state.vectorstore.persist()
                        st.success(f"成功添加 {len(splits)} 个文本块！")
                    else:
                        st.warning("未找到可处理的文档")
            else:
                st.warning("请先上传文档")
        
        st.markdown("---")
        
        if st.session_state.vectorstore is not None:
            doc_count = len(st.session_state.vectorstore.get()['documents'])
            st.info(f"📊 当前知识库：{doc_count} 个文本块")
        else:
            st.info("📊 当前知识库：0 个文本块")
        
        if st.button("🗑️ 清空对话历史"):
            st.session_state.messages = []
            st.session_state.memory.clear()
            st.success("对话历史已清空！")
    
    st.subheader("💬 问答交互")
    
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    if prompt := st.chat_input("请输入你的问题..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)
        
        if st.session_state.vectorstore is None:
            st.session_state.vectorstore = load_vectorstore()
        
        doc_count = len(st.session_state.vectorstore.get()['documents'])
        if doc_count == 0:
            with st.chat_message("assistant"):
                response = "知识库为空，请先上传文档并构建知识库。"
                st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
        else:
            with st.chat_message("assistant"):
                with st.spinner("正在思考..."):
                    qa_chain = get_qa_chain(st.session_state.vectorstore)
                    result = qa_chain.invoke({"question": prompt})
                    response = result["answer"]
                    st.markdown(response)
                    
                    with st.expander("📄 查看参考文档"):
                        for i, doc in enumerate(result["source_documents"], 1):
                            st.markdown(f"**文档 {i}:**")
                            st.text(doc.page_content[:300] + "...")
            
            st.session_state.messages.append({"role": "assistant", "content": response})


if __name__ == "__main__":
    main()
