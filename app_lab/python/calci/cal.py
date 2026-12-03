def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def divide(a, b):
    if b == 0:
        raise ZeroDivisionError("Denominator cannot be 0")
    return a / b