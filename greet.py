import sys


def greet(name):
    return f"Hallo, {name}!"


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "Welt"
    print(greet(name))
