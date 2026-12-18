
# Name: Sohom Sarkar
# Roll No: RU-25-11440
# Unit: 1
# Question: 1.1

import math

while True:
    print("\n===== NUMBER THEORY MENU =====")
    print("1. Prime Factors and Prime Check")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Enter a number greater than 1")
        else:
            count = 0
            print("Prime Factors:")

            for i in range(2, n + 1):
                while n % i == 0:
                    print(i, end=" ")
                    n //= i
                    count += 1

            print()

    elif choice == 2:
        n = int(input("Enter a number: "))
        original = n

        # Armstrong check
        digits = len(str(n))
        total = sum(int(d) ** digits for d in str(n))

        if total == original:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome check
        if str(original) == str(original)[::-1]:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        gcd = math.gcd(a, b)
        lcm = abs(a * b) // gcd if gcd != 0 else 0

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass
        print("This option will be available in future.")

    elif choice == 6:
        print("Program Exited Successfully!")
        break

    else:
        print("Invalid choice! Try again.")
        continue
