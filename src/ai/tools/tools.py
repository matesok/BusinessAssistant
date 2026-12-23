from datetime import time, date

from langchain_core.messages import ToolMessage
from langchain_core.tools import tool
from langgraph.prebuilt import ToolRuntime
from langgraph.types import Command

from src.models.order import OrderDraft, OrderState
from src.service.menu_service import (
    get_bakery_menu,
    calculate_cake_price
)
from src.service.availablity_service import (
    check_availability
)
from src.service.order_service import prepare_order_summary, format_order_summary, save_order


@tool("get_cake_menu")
def get_cake_menu_tool() -> list[dict]:
    """
    Retrieve the current bakery menu, including available
    cake flavors and prices per serving.

    Use this tool whenever the customer asks about:
    - Available cake flavors.
    - The bakery menu or cake selection.
    - Prices of available cakes.
    - Whether a specific cake flavor is offered.

    This tool is the authoritative source of menu information.
    """
    return [
        item.model_dump(mode="json")
        for item in get_bakery_menu()
    ]


@tool("check_availability", parse_docstring=True)
def check_availability_tool(
        pickup_date: date,
        pickup_time: time
) -> dict:
    """Check whether a specific cake pickup slot is available.

    Use when the customer asks whether a cake can be collected
    on a specific date and at a specific time.

    Both date and time must be known before calling this tool.
    This tool checks availability but does not reserve a slot.

    Args:
        pickup_date: Desired pickup date in YYYY-MM-DD format.
        pickup_time: Local bakery pickup time in HH:MM:SS format,
            without a timezone.
    """
    return check_availability(
        pickup_date, pickup_time
    ).model_dump(mode="json")


@tool("calculate_cake_price", parse_docstring=True)
def calculate_cake_price_tool(
        flavor: str,
        servings: int
) -> dict:
    """Calculate the total base price of a cake in PLN.

    Use when the customer requests a total cake price or
    an order price estimate.

    Both flavor and number of servings must be known.
    The calculation uses the bakery's current price list.
    Additional decoration costs are not included.

    Args:
        flavor: Cake flavor from the bakery menu,
            for example malinowy or czekoladowy.
        servings: Total number of cake servings.
            Must be a positive integer.
    """
    return calculate_cake_price(
        flavor, servings
    ).model_dump(mode="json")


@tool
def update_order_draft_tool(
        provided_order: OrderDraft,
        runtime: ToolRuntime
) -> Command:
    """Create or update the customer's cake order draft.

    Use only when the customer explicitly wants to place
    an order or modify an existing order.

    Provide only new or changed order details.
    Do not use for hypothetical questions or price inquiries.
    """

    return Command(
        update={
            "current_order": provided_order,
            "order_state": OrderState.DRAFT,
            "messages": [
                ToolMessage(
                    content="Order draft changes applied.",
                    tool_call_id=runtime.tool_call_id,
                )
            ],
        }
    )


@tool
def cancel_order_draft_tool(runtime: ToolRuntime) -> Command:
    """Cancel an customer's cake order draft.

    Use only when the customer explicitly wants to cancel an order.
    """
    return Command(
        update={
            "current_order": None,
            "order_state": OrderState.CANCELLED,
            "messages": [
                ToolMessage(
                    content="Order draft canceled.",
                    tool_call_id=runtime.tool_call_id,
                )
            ]
        }
    )


@tool(return_direct=True)
def prepare_order_summary_tool(runtime: ToolRuntime) -> Command:
    """Prepare and validate the customer's current cake order summary.

    Use this tool when:
    - The customer asks for an order summary.
    - The customer asks to review their order details.
    - All required order details have been collected (Active order: true & Order complete: false)

    The tool reads the current order from the application state.
    It checks completeness, availability and calculates the price.

    If the order is incomplete or invalid, the tool returns
    information about the missing or invalid details.

    This tool does not confirm the order or reserve a pickup slot.
    """
    current_order = runtime.state['current_order']
    summary = prepare_order_summary(current_order)

    return Command(

        update={
            "order_summary": summary,
            "order_state": OrderState.AWAITING_CONFIRMATION,
            "messages": [
                ToolMessage(
                    content=format_order_summary(summary),
                    tool_call_id=runtime.tool_call_id,
                )
            ]
        }
    )


@tool
def save_order_for_bakery_approval(runtime: ToolRuntime):
    """
    Save the current order for bakery approval.

    Use only when the customer explicitly confirms
    the latest order summary without requesting changes.

    The order must be in AWAITING_CONFIRMATION state.

    Submitting an order does not guarantee bakery acceptance.
    """
    order_state = runtime.state['order_state']
    if order_state == OrderState.AWAITING_CONFIRMATION:
        order_summary = runtime.state.get("order_summary")
        customer_id = runtime.config['configurable']['thread_id']
        order_id = save_order(customer_id, order_summary)
        return Command(
            update={
                "order_state": OrderState.SUBMITTED,
                "submitted_order_id": order_id,
                "messages": [
                    ToolMessage(
                        content=f"Order with id: {order_id} submitted successfully.",
                        tool_call_id=runtime.tool_call_id,
                    )
                ]
            }
        )
    return ToolMessage(
        content="""Order submission failed because the order is not in
AWAITING_CONFIRMATION state.

If the draft is complete, prepare the order summary.
Otherwise, collect the missing required details.""",
        tool_call_id=runtime.tool_call_id,
        status="error"
    )


def tools():
    return [get_cake_menu_tool, check_availability_tool, calculate_cake_price_tool, update_order_draft_tool,
            cancel_order_draft_tool, prepare_order_summary_tool, save_order_for_bakery_approval]
