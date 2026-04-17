import os
import sys
from dotenv import load_dotenv

load_dotenv()

COLLECTION_NAME = "pdf_documents"
CONNECTION_STRING = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/vectordb")


def get_embeddings():
    if os.getenv("OPENAI_API_KEY"):
        from langchain_openai import OpenAIEmbeddings
        return OpenAIEmbeddings(model="text-embedding-3-small")
    elif os.getenv("GOOGLE_API_KEY"):
        from langchain_google_genai import GoogleGenerativeAIEmbeddings
        return GoogleGenerativeAIEmbeddings(model="models/embedding-001")
    else:
        print("Erro: defina OPENAI_API_KEY ou GOOGLE_API_KEY no arquivo .env")
        sys.exit(1)


def get_vectorstore():
    from langchain_postgres import PGVector
    embeddings = get_embeddings()
    return PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        use_jsonb=True,
    )


def search(query: str, k: int = 10):
    vectorstore = get_vectorstore()
    results = vectorstore.similarity_search_with_score(query, k=k)
    return results
