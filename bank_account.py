import os

FILE_NAME = "account.txt"


class BankAccount:
    def __init__(self, name, acc_no, balance=0):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("❌ Invalid deposit amount.")
            return
        self.balance += amount
        print(f"✅ Deposited ₹{amount}")

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid withdrawal amount.")
            return
        if amount > self.balance:
            print("❌ Insufficient balance.")
            return
        self.balance -= amount
        print(f"✅ Withdrawn ₹{amount}")

    def show_balance(self):
        print(f"💰 Current Balance: ₹{self.balance}")

    def save(self):
        with open(FILE_NAME, "w") as file:
            file.write(f"{self.name},{self.acc_no},{self.balance}")

    @staticmethod
    def load():
        if not os.path.exists(FILE_NAME):
            return None

        with open(FILE_NAME, "r") as file:
            data = file.read().strip().split(",")
            if len(data) != 3:
                return None
            name, acc_no, balance = data
            return BankAccount(name, acc_no, float(balance))


def main():
    account = BankAccount.load()

    if account is None:
        print("🏦 Create New Bank Account")
        name = input("Enter name: ")
        acc_no = input("Enter account number: ")
        account = BankAccount(name, acc_no)
        account.save()
        print("✅ Account created successfully!")

    while True:
        print("\n🏦 Bank Menu")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            amount = float(input("Enter amount to deposit: "))
            account.deposit(amount)
            account.save()

        elif choice == "2":
            amount = float(input("Enter amount to withdraw: "))
            account.withdraw(amount)
            account.save()

        elif choice == "3":
            account.show_balance()

        elif choice == "4":
            print("👋 Thank you for banking with us!")
            break

        else:
            print("❌ Invalid choice. Try again.")


if __name__ == "__main__":
    main()
