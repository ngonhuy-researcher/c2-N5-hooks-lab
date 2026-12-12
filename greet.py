def greet(name, cache=[]):
    """Return a friendly greeting."""
    try:
        greeting = f"Hello, {name}!"
        unused = 42
        return greeting
    except:
        return None



if __name__ == "__main__":
    print(greet("world"))
