# from langchain_community.vectorstores import FAISS
# from langchain_huggingface import HuggingFaceEmbeddings
# from langchain_google_genai import ChatGoogleGenerativeAI
# from google import genai
# from dotenv import load_dotenv
# import os

# # Load env
# load_dotenv()
# GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# # Embeddings
# embedding_model = HuggingFaceEmbeddings(
#     model_name="sentence-transformers/all-mpnet-base-v2"
# )

# # Vector DB
# vector_db = FAISS.load_local(
#     "vector_store",
#     embedding_model,
#     allow_dangerous_deserialization=True
# )

# # Gemini LLM
# # llm = ChatGoogleGenerativeAI(
# #     model="gemini-2.0-flash",   # fast + cheap
# #     google_api_key=GOOGLE_API_KEY
# # )
# llm = ChatGoogleGenerativeAI(
#     model="gemini-2.0-flash",
#     google_api_key=GOOGLE_API_KEY
# )

# def query_rag(question: str):
#     docs = vector_db.similarity_search(question, k=3)

#     context = "\n\n".join([doc.page_content for doc in docs])

#     prompt = f"""
# You are a helpful assistant.

# Answer ONLY from the context below.
# If the answer is not present, say "I don't know".

# Context:
# {context}

# Question:
# {question}
# """

#     response = llm.invoke(prompt)

#     return {
#         "question": question,
#         "answer": response.content
#     }


from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

# Load env (optional now, no API key needed for Ollama)
load_dotenv()

# -----------------------------
# Embeddings
# -----------------------------
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-mpnet-base-v2"
)

# -----------------------------
# Vector DB
# -----------------------------
vector_db = FAISS.load_local(
    "vector_store",
    embedding_model,
    allow_dangerous_deserialization=True
)

# -----------------------------
# Ollama LLM (LOCAL)
# -----------------------------
llm = ChatOllama(
    #model="llama3",
    model="phi3",   # or "mistral" if lighter model needed
    temperature=0
)

# -----------------------------
# RAG FUNCTION
# -----------------------------
def query_rag(question: str):
    # Retrieve top-k relevant chunks
    docs = vector_db.similarity_search(question, k=3)

    # Combine context
    context = "\n\n".join([doc.page_content for doc in docs])

    # Prompt
    prompt = f"""
You are a helpful assistant.

Answer ONLY from the context below.
If the answer is not present, say "I don't know".

Context:
{context}

Question:
{question}
"""

    # Ollama inference
    response = llm.invoke(prompt)

    return {
        "question": question,
        "answer": response.content
    }