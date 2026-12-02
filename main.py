"""Basic Python syntax demo (Week 1)."""


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def total_marks(marks: list[int]) -> int:
    """Add all marks in the list."""
    total = 0
    for mark in marks:
        total += mark
    return total


def grade(percentage: float) -> str:
    """Convert a percentage into a grade."""
    if percentage >= 75:
        return "A"
    elif percentage >= 50:
        return "B"
    return "C"


def main() -> None:
    name = "Sneha"
    marks = [80, 72, 91]
    student = {"name": name, "marks": marks}

    print(greet(student["name"]))
    total = total_marks(marks)
    percentage = total / len(marks)
    print(f"Total: {total}, Percentage: {percentage:.1f}, Grade: {grade(percentage)}")


if __name__ == "__main__":
    main()
