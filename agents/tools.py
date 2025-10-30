"""Tools for the planning agents to handle dates and other utility functions."""
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from typing import Any, Callable, Dict
from agno.tools import tool


@tool(
    name="get_current_date",
    description="Get today's date in ISO format (YYYY-MM-DD). Use this to know what date it is today.",
    stop_after_tool_call=True,
    requires_confirmation=False,
    cache_results=False
)
def get_current_date() -> str:
    """
    Get the current date in ISO format.

    Returns:
        str: The current date in 'YYYY-MM-DD' format.
    """
    return datetime.now().date().isoformat()


@tool(
    name="add_to_date",
    description=(
        "Add a certain number of days, weeks, months, or years to a given date. "
        "Input date must be in ISO format (YYYY-MM-DD)."
    ),
    stop_after_tool_call=True,
    requires_confirmation=False,
    cache_results=False
)
def add_to_date(initial_date: str, amount: int, unit: str) -> str:
    """
    Compute a new date by adding a time duration to an initial date.

    Args:
        initial_date (str): The starting date in 'YYYY-MM-DD' format.
        amount (int): The number of units to add (can be negative to subtract).
        unit (str): The unit of time — one of ['days', 'weeks', 'months', 'years'].

    Returns:
        str: The resulting date in ISO format.
    """
    valid_units = ["days", "weeks", "months", "years"]
    if unit not in valid_units:
        raise ValueError(f"Invalid unit '{unit}'. Must be one of {valid_units}.")

    base_date = datetime.strptime(initial_date, "%Y-%m-%d")

    if unit == "days":
        new_date = base_date + timedelta(days=amount)
    elif unit == "weeks":
        new_date = base_date + timedelta(weeks=amount)
    elif unit == "months":
        new_date = base_date + relativedelta(months=amount)
    elif unit == "years":
        new_date = base_date + relativedelta(years=amount)

    return new_date.date().isoformat()
