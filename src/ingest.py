import os
import sys
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

COLLECTION_NAME = "pdf_documents"
CONNECTION_STRING = os.getenv("DATABASE_URL", "postgresql+psycopg://postgres:postgres@localhost:5432/vectordb")
PDF_PATH = os.path.join(os.path.dirname(__file__), "..", "document.pdf")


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


def ingest_pdf(pdf_path: str):
    from langchain_postgres import PGVector

    if not os.path.exists(pdf_path):
        print(f"Erro: arquivo '{pdf_path}' não encontrado.")
        print("Coloque seu PDF na raiz do projeto com o nome 'document.pdf'.")
        sys.exit(1)

    print(f"Carregando PDF: {pdf_path}")
    loader = PyPDFLoader(pdf_path)
    documents = loader.load()
    print(f"Páginas carregadas: {len(documents)}")

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_documents(documents)
    print(f"Chunks gerados: {len(chunks)}")

    embeddings = get_embeddings()

    print("Conectando ao banco e salvando vetores...")
    vectorstore = PGVector(
        embeddings=embeddings,
        collection_name=COLLECTION_NAME,
        connection=CONNECTION_STRING,
        use_jsonb=True,
    )

    vectorstore.add_documents(chunks)
    print("Ingestão concluída com sucesso!")


if __name__ == "__main__":
    ingest_pdf(PDF_PATH)
