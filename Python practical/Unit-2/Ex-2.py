
def fibonacci(n):

    if n <= 0:
        return

    if n == 1:
        print(0)
        return

    print(0, 1, end=" ")

    def fib(a, b, count):

        if count == 0:
            return

        print(a + b, end=" ")

        fib(b, a + b, count - 1)

    fib(0, 1, n - 2)


# 2. Factorial

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# 3. Recursive List Sum

def list_sum(lst):

    if len(lst) == 0:
        return 0

    return lst[0] + list_sum(lst[1:])


# 4. Recursive Binary Search

def binary_search(arr, low, high, key):

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == key:
        return mid

    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)

    else:
        return binary_search(arr, mid + 1, high, key)


# Default Arguments

def student(name, course="B.Tech CSE"):
    print("Name:", name)
    print("Course:", course)


# Keyword Arguments

def employee(name, salary):
    print("Employee:", name)
    print("Salary:", salary)


# Local and Global Scope

total_operations = 0

def calculate(a, b):

    global total_operations

    result = a + b

    total_operations += 1

    return result


# Main Menu

while True:

    print("\n===== RECURSIVE TOOLKIT =====")
    print("1. Fibonacci")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Scope Demonstration")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        n = int(input("Enter number of terms: "))
        fibonacci(n)
        print()

    elif choice == 2:

        n = int(input("Enter number: "))
        print("Factorial:", factorial(n))

    elif choice == 3:

        lst = list(map(int, input("Enter numbers: ").split()))

        print("List Sum:", list_sum(lst))

    elif choice == 4:

        arr = list(map(int, input("Enter sorted numbers: ").split()))

        key = int(input("Enter search element: "))

        result = binary_search(arr, 0, len(arr) - 1, key)

        if result != -1:
            print("Element found at index:", result)
        else:
            print("Element not found.")

    elif choice == 5:

        student("Anchal")

        student(name="Anchal", course="CSE AI")

        employee(salary=25000, name="Rahul")

    elif choice == 6:

        print("Addition:", calculate(10, 20))

        print("Total Operations:", total_operations)

    elif choice == 7:

        numbers = list(map(int,
                    input("Enter numbers separated by spaces: ").split()))

        # Remove Negative Numbers
        positive = list(filter(lambda x: x >= 0, numbers))

        # Extract Even Numbers
        even = list(filter(lambda x: x % 2 == 0, positive))

        # Square Each Number
        squared = list(map(lambda x: x ** 2, even))

        # Apply 10% Discount
        discounted = list(map(lambda x: x * 0.90, squared))

        print("Original List:", numbers)
        print("Positive Numbers:", positive)
        print("Even Numbers:", even)
        print("Squared Values:", squared)
        print("Discounted Values:", discounted)

    elif choice == 8:

        print("Program Exited.")
        break

    else:
        print("Invalid Choice!")
