from langchain_core.messages import HumanMessage, AIMessage
from langgraph.constants import END

from src.ai.conversation import interact
from src.ai.prompts import WELCOME_MESSAGE
from src.assistant.state import AssistantState


def chatbot_node(state: AssistantState) -> dict:
    if not state["messages"]:
        return {
            "messages": [AIMessage(content=WELCOME_MESSAGE)]
        }

    response = interact(state["messages"], state["current_order"])

    return {"messages": [response]}


def human_node(state: AssistantState) -> dict:
    print(f"Assistant: {state['messages'][-1].content}")

    user_input = input("You: ")

    return {
        "messages": [HumanMessage(content=user_input)]
    }


def maybe_exit_human_node(state: AssistantState) -> str:
    last_message = state["messages"][-1].content

    if last_message.strip().lower() in {"exit", "quit"}:
        return END

    return "chatbot"
