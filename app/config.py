import os
from dotenv import load_dotenv
from langchain_chroma import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

load_dotenv()

llm = ChatGoogleGenerativeAI(model=os.getenv("CHAT_MODEL", "gemini-3.8-flash"))
embeddings = GoogleGenerativeAIEmbeddings(
    model=os.getenv("EMBED_MODEL", "gemini-embedding-2")
)

store = Chroma(
    collection_name="documents",
    embedding_function=embeddings,
    persist_directory="chroma_db",
    collection_metadata={"hnsw:space": "cosine"},
)