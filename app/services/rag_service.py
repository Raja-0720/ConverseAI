from app.rag.loader import load_pdf
from app.rag.splitter import split_documents
from app.rag.retriever import create_retriever


class RAGService:
    def __init__(self):
        self.retriever = None

    def load_document(self, pdf_path: str):
        docs = load_pdf(pdf_path)
        chunks = split_documents(docs)
        self.retriever = create_retriever(chunks)

    def search(self, query: str):
        if self.retriever is None:
            return []

        return self.retriever.invoke(query)


rag_service = RAGService()