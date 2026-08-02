from app.rag.vectorstore import create_vectorstore


def create_retriever(chunks):
    """
    Create a retriever from document chunks.
    """

    vectorstore = create_vectorstore(chunks)

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 3}
    )

    return retriever