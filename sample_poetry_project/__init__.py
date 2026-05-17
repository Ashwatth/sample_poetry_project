"""Sample Poetry Project - A demonstration project."""

__version__ = "0.1.0"


def greet(name: str) -> str:
    """
    Greet someone by name.

    Args:
        name: The name of the person to greet

    Returns:
        A greeting message
    """
    message = f"Hello, {name}!"
    print(message)
    return message
