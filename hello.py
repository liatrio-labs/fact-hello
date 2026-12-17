"""A tiny hello-world app used to demo fact."""

import sys


def greet(name: str = "world") -> str:
    return f"Hello, {name}!"


def main(argv: list[str]) -> str:
    """Greet the first argument, or the world when there is none."""
    return greet(argv[1]) if len(argv) > 1 else greet()


if __name__ == "__main__":
    print(main(sys.argv))
