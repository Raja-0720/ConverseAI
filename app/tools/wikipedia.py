from langchain_core.tools import tool
import wikipedia


@tool
def wikipedia_search(query: str) -> str:
    """
    Search Wikipedia and return a short summary.
    """

    try:
        wikipedia.set_lang("en")
        return wikipedia.summary(query, sentences=3)

    except Exception as e:
        return f"Wikipedia Error: {e}"