from langgraph.prebuilt import ToolNode

from app.core.llm import llm_with_tools
from app.tools.calculator import calculator
from app.tools.wikipedia import wikipedia_search
from app.tools.search import search_tool

tool_node = ToolNode(
    tools=[
        calculator,
        wikipedia_search,
        search_tool,
    ]
)


def chatbot(state):
    response = llm_with_tools.invoke(state["messages"])

    return {
        "messages": [response]
    }