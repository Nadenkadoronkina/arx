print("Hello, World!")

def main():
    print("Программа запущена")

def add_numbers(a, b):
    """Сложение двух чисел"""
    return a + b

if __name__ == "__main__":
    main()
    result = add_numbers(5, 3)
    print(f"5 + 3 = {result}")