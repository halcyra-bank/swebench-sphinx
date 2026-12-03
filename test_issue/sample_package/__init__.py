class Square:
    """A class representing a square figure."""

    def __init__(self, width: int, height: int) -> None:
        self.width = width
        self.height = height

    def area(self) -> int:
        """Calculate the area of the square."""
        return self.width * self.height

def my_function(x: int, y: int) -> str:
    """A function that returns a string."""
    return f"{x} + {y}"

class CallableClass:
    """A class that is callable."""

    def __call__(self, x: int) -> int:
        """Call the instance."""
        return x * 2
