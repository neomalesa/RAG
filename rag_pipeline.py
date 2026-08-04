import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Constants
CHROMA_PATH = "chroma_db"
PDF_PATH = "handbook.pdf"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

# Ensure API Key is available for OpenAI
# You can easily swap this out for ChatGoogleGenerativeAI if preferred
def get_llm():
    if "OPENAI_API_KEY" not in os.environ:
        # Fallback dummy LLM for testing if no key is provided, or you can just raise an error
        raise ValueError("Please set OPENAI_API_KEY in your environment to use the LLM.")
    return ChatOpenAI(model="gpt-3.5-turbo", temperature=0)

def process_handbook():
    """
    Part 1: Process the Handbook
    - Loads PDF
    - Extracts text
    - Splits into chunks
    - Generates embeddings
    - Stores in vector database (Chroma)
    """
    if not os.path.exists(PDF_PATH):
        raise FileNotFoundError(f"{PDF_PATH} does not exist.")

    # 1. Load Handbook
    loader = PyPDFLoader(PDF_PATH)
    documents = loader.load()

    # 2. Split Text
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
        length_function=len
    )
    chunks = text_splitter.split_documents(documents)

    # 3 & 4. Generate Embeddings & Store
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    
    # We clear the old database to avoid duplication on re-runs
    if os.path.exists(CHROMA_PATH):
        import shutil
        shutil.rmtree(CHROMA_PATH)
        
    db = Chroma.from_documents(
        documents=chunks, 
        embedding=embeddings, 
        persist_directory=CHROMA_PATH
    )
    db.persist()
    return db

def ask_question(question: str):
    """
    Part 2: Retrieve Information
    - Generate embedding for question
    - Search vector DB
    - Retrieve chunks
    - Generate answer with LLM
    """
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    
    if not os.path.exists(CHROMA_PATH):
        db = process_handbook()
    else:
        db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embeddings)

    # Search Vector DB
    retriever = db.as_retriever(search_kwargs={"k": 3})
    docs = retriever.invoke(question)

    if not docs:
        return {
            "answer": "Answer is not available.",
            "source": "None"
        }

    # Format the context
    context = "\n\n".join([doc.page_content for doc in docs])
    
    # Extract source (Page number)
    # PyPDFLoader usually stores page index starting from 0, so we add 1
    sources = set([str(doc.metadata.get("page", 0) + 1) for doc in docs])
    source_str = "Page " + ", ".join(sources) if sources else "Unknown"

    try:
        llm = get_llm()
    except ValueError as e:
        # If API key isn't set, return a mock answer for testing purposes
        return {
            "answer": "Mock Answer: " + context[:100] + "...",
            "source": source_str
        }

    # Prompt Template
    template = """Use the following pieces of context from the handbook to answer the question at the end. 
If the context does not contain the answer, simply respond with exactly "Answer is not available.". Do not try to make up an answer.

Context:
{context}

Question: {question}
Answer:"""
    
    prompt = PromptTemplate.from_template(template)
    
    chain = (
        {"context": lambda x: context, "question": RunnablePassthrough()}
        | prompt
        | llm
        | StrOutputParser()
    )

    answer = chain.invoke(question)
    
    # If the LLM determines the answer is not available based on prompt instructions
    if "Answer is not available." in answer:
        source_str = "None"

    return {
        "answer": answer.strip(),
        "source": source_str
    }
