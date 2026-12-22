
import math

while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))

    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        n = int(input("Enter a positive number: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        # Prime Check
        if n > 1:
            prime = True

            for i in range(2, int(math.sqrt(n)) + 1):
                if n % i == 0:
                    prime = False
                    break

            if prime:
                print(n, "is a Prime Number")
            else:
                print(n, "is Not a Prime Number")
        else:
            print(n, "is Not a Prime Number")

        # Prime Factors
        num = n
        factors = []

        for i in range(2, num + 1):
            while num % i == 0:
                factors.append(i)
                num //= i

        print("Prime Factors:", factors)

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong Number
        num = n
        total = 0
        digits = str(abs(n))
        power = len(digits)

        while num > 0:
            digit = num % 10
            total += digit ** power
            num //= 10

        if n >= 0 and total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome Number
        if n >= 0 and str(n) == str(n)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)

        if a == 0 and b == 0:
            print("GCD and LCM are undefined.")
        else:
            lcm = abs(a * b) // gcd

            print("GCD =", gcd)
            print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter positive rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")

            print()

    elif choice == 5:
        print("Future option is under development.")
        pass

    elif choice == 6:
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid choice! Try again.")
        continue
