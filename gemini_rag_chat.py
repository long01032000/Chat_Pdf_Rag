import streamlit as st
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os
import tempfile
from langchain_google_genai import GoogleGenerativeAIEmbeddings
import google.generativeai as genai
from langchain_community.vectorstores import FAISS
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Not found key")
    st.stop()
    
genai.configure(api_key=api_key)

#Helper Function
def get_pdf_text(pdf_docs):
    text = ""
    try:
        for pdf in pdf_docs:
            with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as tmp_file:
                tmp_file.write(pdf.read())
                tmp_file_path = tmp_file.name
            
            pdf_reader = PyPDFLoader(tmp_file_path)
            for page in pdf_reader.load_and_split():
                text += page.page_content
            #Xoa file tam
            os.unlink(tmp_file_path)
    except Exception as e:
        st.error(f"loi doc file: {str(e)}")
    return text                
    
def get_text_chunks(text):
    try:
        text_splitter = RecursiveCharacterTextSplitter(chunk_size =10000,chunk_overlap = 1000)
        chunks = text_splitter.split_text(text)
        return chunks
    except Exception as e:
        st.error(f"Error split chunk: {str(e)}")
        return[]

def get_vector_store(text_chunks):
    try:
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        #FAISS : Facebook Ai Simulate Search
        vector_store = FAISS.from_texts(text_chunks,embedding=embeddings)
        vector_store.save_local("faiss_index")
        st.success("Document was analyzed success, ready to answer your question ")
    except Exception as e:
        st.error(f"Error save vector database: {str(e)}")

def get_conservation_chain():
    prompt_template = """
    Trả lời câu hỏi một cách chi tiết nhất có thể dựa trên ngữ cảnh được cung cấp. Nếu câu trả lời không có trong ngữ cảnh được cung cấp, hãy nói, "Câu trả lời không có trong ngữ cảnh."
    Không cung cấp thông tin sai lệch.

    Ngữ cảnh: {context}
    Câu hỏi: {question}

    Answer:
    """
    try:
        #Temperature là chỉ số khiến bot có sáng tạo hay không?
        #PromtTemplate dạy cách trả lời
        model = ChatGoogleGenerativeAI(model="gemini-2.0-flash",temperature=0.3) 
        prompt = PromptTemplate(template=prompt_template,input_variables=["context","question"])
        chain = load_qa_chain(model, chain_type="stuff",prompt=prompt)   
        return chain
    except Exception as e:
        st.error(f"Error on process : {str(e)}")
        return None

def user_input(user_question):
    try:
        embeddings = GoogleGenerativeAIEmbeddings(model="models/embedding-001")
        if not os.path.exists("faiss_index"):
            st.error("Not found FAISS Index,Please upload document at first")
            return 
        new_db = FAISS.load_local("faiss_index",embeddings,allow_dangerous_deserialization=True)
        docs = new_db.similarity_search(user_question)
        chain = get_conservation_chain()
        if not chain:
            return
        response = chain (
            {"input_documents":docs, "question":user_question},
            return_only_outputs=True
        )
        st.write("Reply:",response["output_text"])
    except Exception as e:
        st.error(f"Error on response the question: {str(e)}")
# set up main page
st.set_page_config(page_title="Chat PDF RAG")
st.title("chat bot analyze pdf doc")

user_question = st.text_input("You can ask a question after chat gpt has done read document")

if user_question:
    user_input(user_question)

with st.sidebar:
    st.title("Menu")
    pdf_docs = st.file_uploader("Upload your pdf",accept_multiple_files=True,type=["pdf"])
    
    if st.button("Analyze the data"):
        if not pdf_docs:
            st.error("Please upload your doc first")
        with st.spinner("Loading..."):
            raw_text = get_pdf_text(pdf_docs)
            if raw_text:
                text_chunks = get_text_chunks(raw_text)
                if text_chunks:
                    get_vector_store(text_chunks)
                else:
                    st.error("Check again document's content ")

#Test