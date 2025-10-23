def ask_number():
    num = None
    while num is None or num < 1 or num > 1000:
        try:
            num = int(input("Input number from 1 to 1000: "))
            if num < 1 or num > 1000:
                print("Number must be between 1 and 1000.")
        except ValueError:
            print("Please enter a valid integer.")
            num = None
    return num


def print_divisors(num):
    print(f"Divisors of {num}: ", end="")
    for i in range(1, num + 1):
        if num % i == 0:
            print(i, end=" ")
    print("")


if __name__ == '__main__':
    number = ask_number()
    print_divisors(number)
    print("Done!")
    
