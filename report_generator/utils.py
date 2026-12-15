from datetime import datetime
from uuid import uuid4

__UNIQUE_NAMES_SET = set()


def generate_unique_name() -> str:
    """
    Generate a unique name using UUID4.

    Returns:
        str: A unique string identifier.

    """
    while True:
        unique_name = "E" + str(uuid4()).replace("-", "")
        if unique_name not in __UNIQUE_NAMES_SET:
            __UNIQUE_NAMES_SET.add(unique_name)
            return unique_name


def date_today() -> str:
    """
    Get today's date in the format YYYY-MM-DD.

    Returns:
        str: Today's date as a string.

    """
    return datetime.now().strftime("%Y-%m-%d")
