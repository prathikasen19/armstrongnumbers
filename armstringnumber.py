def is_armstrong(number):
    number = abs(number)   # Handle negative numbers
    digits = str(number)
    power = len(digits)

    total = 0

    for digit in digits:
        total = total + (int(digit) ** power)

    if total == number:
        return True
    else:
        return False


def main():
    try:
        n = int(input("Enter an integer: "))

        if is_armstrong(n):
            print(n, "is an Armstrong number.")
        else:
            print(n, "is not an Armstrong number.")

    except ValueError:
        print("Please enter a valid integer.")


main()