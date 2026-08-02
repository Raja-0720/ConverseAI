from langchain_core.tools import tool

from app.services.rag_service import rag_service


@tool
def pdf_search(query: str) -> str:
    """
    Search the uploaded PDF for relevant information.
    """

    results = rag_service.search(query)

    if not results:
        return "No PDF has been uploaded or no relevant information was found."

    context = "\n\n".join(
        doc.page_content for doc in results
    )

    return context