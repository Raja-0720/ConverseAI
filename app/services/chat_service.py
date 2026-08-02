from langchain_core.messages import HumanMessage
from app.database.models import save_message
from app.graph.builder import graph
from app.database.models import save_message


def chat(session_id: str, message: str) -> str:
    """
    Process a user message using LangGraph with conversation memory.
    """

    config = {
        "configurable": {
            "thread_id": session_id
        }
    }

    result = graph.invoke(
        {
            "messages": [
                HumanMessage(content=message)
            ]
        },
        config=config,
    )

    response = result["messages"][-1].content

    # Save User Message
    save_message(session_id, "user", message)

    # Save Assistant Response
    save_message(session_id, "assistant", response)

    return response