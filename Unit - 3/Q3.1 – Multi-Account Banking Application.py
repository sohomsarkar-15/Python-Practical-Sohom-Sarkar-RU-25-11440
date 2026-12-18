
# Name: Sohom Sarkar
# Roll No: RU-25-11440
# Unit: 3
# Question: 3.1

class BankAccount:

    total_accounts = 0
    interest_rate = 5

    def __init__(self, account_number, name, balance):
        self._account_number = account_number
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1
        self.transaction_history.append("Account Created")

    # Static Method
    @staticmethod
    def validate_account(account_number):
        return account_number.isdigit() and len(account_number) == 10

    # Deposit Method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            self.transaction_history.append(
                f"Deposited: Rs. {amount}"
            )
            print("Amount Deposited Successfully!")
        else:
            print("Invalid Amount!")

    # Withdraw Method
    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid Amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            self.transaction_history.append(
                f"Withdrawn: Rs. {amount}"
            )
            print("Withdrawal Successful!")
        else:
            print("Insufficient Balance!")

    # Transfer Method
    def transfer(self, receiver, amount):
        if amount <= 0:
            print("Invalid Transfer Amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            receiver.__balance += amount

            self.transaction_history.append(
                f"Transferred Rs. {amount} to {receiver.name}"
            )

            receiver.transaction_history.append(
                f"Received Rs. {amount} from {self.name}"
            )

            print("Transfer Successful!")
        else:
            print("Insufficient Balance!")

    # Display Balance
    def display_balance(self):
        print("Account Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Available Balance: Rs.", self.__balance)

    # Transaction History
    def show_history(self):
        print("\nTransaction History:")
        for transaction in self.transaction_history:
            print(transaction)

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):
        cls.interest_rate = rate
        print("Interest Rate Updated:", cls.interest_rate, "%")

    # Display Total Accounts
    @classmethod
    def show_total_accounts(cls):
        print("Total Bank Accounts:", cls.total_accounts)


# Main Program
accounts = {}

while True:

    print("\n===== BANKING APPLICATION =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Transfer Money")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter Your Choice: ")

    if choice == "1":

        account_number = input("Enter 10 Digit Account Number: ")

        if not BankAccount.validate_account(account_number):
            print("Invalid Account Number!")
            continue

        if account_number in accounts:
            print("Account Already Exists!")
            continue

        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Balance: "))

        if balance < 0:
            print("Balance Cannot Be Negative!")
            continue

        accounts[account_number] = BankAccount(
            account_number, name, balance
        )

        print("Account Created Successfully!")

    elif choice == "2":

        number = input("Enter Account Number: ")

        if number in accounts:
            amount = float(input("Enter Deposit Amount: "))
            accounts[number].deposit(amount)
        else:
            print("Account Not Found!")

    elif choice == "3":

        number = input("Enter Account Number: ")

        if number in accounts:
            amount = float(input("Enter Withdrawal Amount: "))
            accounts[number].withdraw(amount)
        else:
            print("Account Not Found!")

    elif choice == "4":

        sender = input("Enter Sender Account Number: ")
        receiver = input("Enter Receiver Account Number: ")

        if sender in accounts and receiver in accounts:
            if sender == receiver:
                print("Cannot Transfer to Same Account!")
            else:
                amount = float(input("Enter Transfer Amount: "))
                accounts[sender].transfer(accounts[receiver], amount)
        else:
            print("Invalid Account Details!")

    elif choice == "5":

        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].display_balance()
        else:
            print("Account Not Found!")

    elif choice == "6":

        number = input("Enter Account Number: ")

        if number in accounts:
            accounts[number].show_history()
        else:
            print("Account Not Found!")

    elif choice == "7":

        rate = float(input("Enter New Interest Rate: "))

        if rate >= 0:
            BankAccount.update_interest_rate(rate)
        else:
            print("Invalid Interest Rate!")

    elif choice == "8":

        BankAccount.show_total_accounts()

    elif choice == "9":

        print("Thank You for Using Banking Application!")
        break

    else:
        print("Invalid Choice! Try Again.")
