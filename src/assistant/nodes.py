from langchain_core.messages import AIMessage

from src.ai.conversation import interact
from src.ai.prompts import WELCOME_MESSAGE
from src.assistant.state import AssistantState


def chatbot_node(state: AssistantState) -> dict:
    if not state["messages"]:
        return {
            "messages": [AIMessage(content=WELCOME_MESSAGE)]
        }

    response = interact(state["messages"], state["current_order"])
    print("CONTENT:", response.content)
    print("TOOL CALLS:", response.tool_calls)
    return {"messages": [response]}

