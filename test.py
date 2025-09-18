def add(a, b):
    return a + b

def unused_function():   # This will trigger a SonarQube "unused code" warning
    pass

print(add(2, 3))
