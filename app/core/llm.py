from langchain_groq import ChatGroq
from app.tools.rag import pdf_search
from app.core.config import settings
from app.tools.calculator import calculator
from app.tools.wikipedia import wikipedia_search
from app.tools.search import search_tool

llm = ChatGroq(
    api_key=settings.GROQ_API_KEY,
    model=settings.MODEL_NAME,
    temperature=settings.TEMPERATURE,
)

llm_with_tools = llm.bind_tools([
    calculator,
    wikipedia_search,
    search_tool,
    pdf_search,
])