
class BankAccount:

    # Class Variables
    total_accounts = 0
    interest_rate = 5

    def __init__(self, name, account_number, balance):

        self.name = name
        self._account_number = account_number
        self.__balance = balance

        self.transaction_history = []

        BankAccount.total_accounts += 1

    # Deposit
    def deposit(self, amount):

        if amount > 0:

            self.__balance += amount

            self.transaction_history.append(
                "Deposited: " + str(amount)
            )

            print("Deposit Successful")

        else:
            print("Invalid Amount")

    # Withdraw
    def withdraw(self, amount):

        if amount <= 0:
            print("Invalid Amount")

        elif amount <= self.__balance:

            self.__balance -= amount

            self.transaction_history.append(
                "Withdrawn: " + str(amount)
            )

            print("Withdrawal Successful")

        else:
            print("Insufficient Balance")

    # Transfer
    def transfer(self, other, amount):

        if amount > 0 and amount <= self.__balance:

            self.__balance -= amount
            other.__balance += amount

            self.transaction_history.append(
                "Transferred: " + str(amount)
            )

            other.transaction_history.append(
                "Received: " + str(amount)
            )

            print("Transfer Successful")

        else:
            print("Transfer Failed")

    # Display Balance
    def display(self):

        print("\nAccount Holder:", self.name)
        print("Account Number:", self._account_number)
        print("Balance:", self.__balance)

    # Class Method
    @classmethod
    def update_interest_rate(cls, rate):

        cls.interest_rate = rate

        print("Interest Rate Updated:", rate)

    # Static Method
    @staticmethod
    def validate_account(number):

        return len(str(number)) == 10 and str(number).isdigit()


# Main Program

accounts = []

while True:

    print("\n===== BANKING SYSTEM =====")

    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Display Accounts")
    print("6. Update Interest Rate")
    print("7. Total Accounts")
    print("8. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:

        name = input("Enter name: ")
        number = input("Enter 10-digit account number: ")

        if BankAccount.validate_account(number):

            balance = float(input("Enter opening balance: "))

            if balance >= 0:

                acc = BankAccount(name, number, balance)

                accounts.append(acc)

                print("Account Created Successfully")

            else:
                print("Invalid Opening Balance")

        else:
            print("Invalid Account Number")

    elif choice == 2:

        number = input("Enter account number: ")

        for acc in accounts:

            if acc._account_number == number:

                amount = float(input("Enter deposit amount: "))
                acc.deposit(amount)
                break

        else:
            print("Account Not Found")

    elif choice == 3:

        number = input("Enter account number: ")

        for acc in accounts:

            if acc._account_number == number:

                amount = float(input("Enter withdrawal amount: "))
                acc.withdraw(amount)
                break

        else:
            print("Account Not Found")

    elif choice == 4:

        sender = input("Enter sender account: ")
        receiver = input("Enter receiver account: ")

        a = None
        b = None

        for acc in accounts:

            if acc._account_number == sender:
                a = acc

            if acc._account_number == receiver:
                b = acc

        if a is not None and b is not None and a != b:

            amount = float(input("Enter transfer amount: "))

            a.transfer(b, amount)

        else:
            print("Invalid Accounts")

    elif choice == 5:

        for acc in accounts:
            acc.display()

    elif choice == 6:

        rate = float(input("Enter new interest rate: "))

        if rate >= 0:
            BankAccount.update_interest_rate(rate)
        else:
            print("Invalid Interest Rate")

    elif choice == 7:

        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == 8:

        print("Thank You!")
        break

    else:
        print("Invalid Choice")
