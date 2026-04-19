from langchain.tools import tool
import datetime


@tool
def get_local_time() -> str:
    """Get the current time"""
    return f"The current time in ISO standard is: {iso_now()}"


@tool
def get_local_date() -> str:
    """Get the current date"""
    return f"The current date in ISO standard is: {iso_now()}"


def iso_now():
    return datetime.datetime.now().isoformat()
