
# Name: Sohom Sarkar
# Roll No: RU-25-11440
# Unit: 2
# Question: 2.2

operations = 0

# Recursive Fibonacci Function
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial Function
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):
    if len(numbers) == 0:
        return 0
    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low, high):
    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


# Default Arguments and Global Scope
def greet(name, message="Welcome"):
    global operations
    operations += 1
    print(message, name)


# Keyword Arguments
def student(name, age):
    global operations
    operations += 1
    print("Student Name:", name)
    print("Student Age:", age)


# Data Transformation Pipeline
def data_pipeline(numbers):

    clean = list(filter(lambda x: x >= 0, numbers))

    even = list(filter(lambda x: x % 2 == 0, clean))

    squared = list(map(lambda x: x ** 2, even))

    discounted = list(map(lambda x: x * 0.90, squared))

    print("Original Data:", numbers)
    print("Clean Data:", clean)
    print("Even Numbers:", even)
    print("Squared Values:", squared)
    print("Discounted Values:", discounted)


# Main Menu
while True:

    print("\n===== FUNCTIONAL DATA PIPELINE =====")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Binary Search")
    print("5. Default Arguments")
    print("6. Keyword Arguments")
    print("7. Data Transformation Pipeline")
    print("8. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        n = int(input("Enter Number of Terms: "))

        if n < 0:
            print("Enter a non-negative number!")
        else:
            for i in range(n):
                print(fibonacci(i), end=" ")
            print()

        operations += 1

    elif choice == "2":

        n = int(input("Enter a Number: "))

        if n < 0:
            print("Factorial is not defined for negative numbers!")
        else:
            print("Factorial:", factorial(n))

        operations += 1

    elif choice == "3":

        numbers = list(map(int, input("Enter Numbers: ").split()))

        print("Sum:", list_sum(numbers))
        operations += 1

    elif choice == "4":

        numbers = list(map(int, input("Enter Sorted Numbers: ").split()))

        if numbers != sorted(numbers):
            print("Please enter numbers in sorted order!")
        else:
            target = int(input("Enter Target Element: "))

            result = binary_search(numbers, target, 0, len(numbers) - 1)

            if result != -1:
                print("Element Found at Index:", result)
            else:
                print("Element Not Found!")

        operations += 1

    elif choice == "5":

        name = input("Enter Your Name: ")
        greet(name)

    elif choice == "6":

        name = input("Enter Student Name: ")
        age = int(input("Enter Student Age: "))

        student(age=age, name=name)

    elif choice == "7":

        numbers = list(map(int, input("Enter Numbers: ").split()))

        data_pipeline(numbers)
        operations += 1

    elif choice == "8":

        print("Total Operations Executed:", operations)
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid Choice! Try Again.")
