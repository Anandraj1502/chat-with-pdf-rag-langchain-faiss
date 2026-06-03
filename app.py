import os
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import FAISS


load_dotenv()

st.set_page_config(
    page_title="Chat with PDF - RAG App",
    page_icon="📄",
    layout="wide"
)

st.title("📄 Chat with PDF using LangChain + FAISS + OpenAI")
st.write("Upload a PDF file and ask questions from its content.")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    st.error("OpenAI API key not found. Create a .env file and add OPENAI_API_KEY=your_api_key_here")
    st.stop()


uploaded_file = st.file_uploader("Upload your PDF file", type=["pdf"])


def create_answer(llm, retriever, question):
    relevant_docs = retriever.invoke(question)

    context = "\n\n".join([doc.page_content for doc in relevant_docs])

    prompt = f"""
You are a helpful PDF assistant.
Answer the user's question using only the PDF context given below.

PDF Context:
{context}

Question:
{question}

Answer:
"""

    response = llm.invoke(prompt)

    return response.content, relevant_docs


if uploaded_file is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(uploaded_file.read())
        temp_pdf_path = temp_file.name

    st.success("PDF uploaded successfully!")

    with st.spinner("Reading PDF..."):
        loader = PyPDFLoader(temp_pdf_path)
        documents = loader.load()

    with st.spinner("Splitting PDF into chunks..."):
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        chunks = text_splitter.split_documents(documents)

    st.info(f"Total text chunks created: {len(chunks)}")

    with st.spinner("Creating FAISS vector database..."):
        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            openai_api_key=api_key
        )
        vectorstore = FAISS.from_documents(chunks, embeddings)

    retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        openai_api_key=api_key
    )

    question = st.text_input("Ask a question from the PDF:")

    if question:
        with st.spinner("Generating answer..."):
            answer, source_docs = create_answer(llm, retriever, question)

        st.subheader("Answer")
        st.write(answer)

        with st.expander("Source Documents"):
            for i, doc in enumerate(source_docs):
                st.write(f"Source {i + 1}")
                st.write(doc.page_content[:700])
                st.write("---")

else:
    st.warning("Please upload a PDF to start chatting.")