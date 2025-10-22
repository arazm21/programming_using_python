def ask_number():
    n = None
    while n is None or n < 1 or n > 100:
        try:
            n = int(input("Enter number from 1 to 100: "))
            if n < 1 or n > 100:
                print("Number must be between 1 and 100.")
        except ValueError:
            print("Please enter a valid integer.")
            n = None
    return n


def fibonacci_list(n):
    fib = []
    a, b = 0, 1
    for i in range(n):
        fib.append(a)
        a, b = b, a + b
    return fib

def print_fib_sequence(fib_sequence):
    print("[", end="")
    for i in range(len(fib_sequence)):
        print(fib_sequence[i], end="")
        if i != len(fib_sequence) - 1:
            print(" ", end="")
    print("]")

if __name__ == "__main__":
    n = ask_number()
    fib_sequence = fibonacci_list(n)
    print_fib_sequence(fib_sequence)
