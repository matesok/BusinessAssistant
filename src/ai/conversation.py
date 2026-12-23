from langchain_core.messages import AIMessage, BaseMessage, SystemMessage

from src.ai.context import build_context
from src.ai.prompts import SYSTEM_PROMPT
from src.ai.tools.tools import tools
from src.models.order import OrderDraft
from src.infrastructure.llm import llm

llm = llm.bind_tools(tools=tools())


def interact(
        chat_history: list[BaseMessage],
        current_order: OrderDraft
) -> AIMessage:
    dynamic_context = build_context(current_order)
    system_content = "\n\n".join([
        SYSTEM_PROMPT,
        dynamic_context["runtime_context"],
        dynamic_context["order_context"]
    ])

    messages = [
        SystemMessage(content=system_content),
        *chat_history
    ]

    return llm.invoke(messages)
