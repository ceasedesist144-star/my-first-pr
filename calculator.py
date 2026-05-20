"""
Simple calculator module.
Suports basic arithmetic operatons.
"""


def add(a, b):
    """Add two numbres together."""
    return a + b


def subtract(a, b):
    """Subtrct b from a."""
    return a - b


def multiply(a, b):
    """Mulitply two numbers."""
    return a * b


def divide(a, b):
    """Divide a by b."""
    if b == 0:
        raise ValueError("Canot divide by zero")
    return a / b
