
class AtmMachine:

    def __init__(self):
        self.pin = None
        self.balance = 0
        self.manu()

    def manu(self):

        while True:
            user_input = input("""
            Hi, How can I help you?

            1. Create PIN
            2. Change PIN
            3. Check Balance
            4. Withdraw Balance
            5. Exit

            Enter your choice: """)

            if user_input == "1":
                self.create_pin()

            elif user_input == "2":
                self.change_pin()

            elif user_input == "3":
                self.check_balance()

            elif user_input == "4":
                self.withdraw_balance()

            elif user_input == "5":
                print("Thank You!")
                return

            else:
                print("Invalid Choice!")

    def create_pin(self):

        user_pin = input("Provide your PIN: ")
        self.pin = user_pin

        user_balance = float(input("Provide your balance: "))
        self.balance = user_balance

        print("PIN created successfully!")

    def change_pin(self):

        if self.pin is None:
            print("First create your PIN!")
            return

        confirmation = input("Forgot your PIN? (Yes/No): ")

        if confirmation.lower() == "yes":

            new_pin = input("Provide your new PIN: ")
            self.pin = new_pin

            print("New PIN created successfully!")

        else:
            old_pin = input("Provide your old PIN: ")

            if old_pin == self.pin:
                new_pin = input("Provide your new PIN: ")
                self.pin = new_pin
                print("PIN changed successfully!")

            else:
                print("Invalid old PIN!")

    def check_balance(self):

        user_pin = input("Enter your PIN: ")

        if user_pin == self.pin:
            print("Your balance:", self.balance)
        else:
            print("Invalid PIN!")

    def withdraw_balance(self):

        user_pin = input("Enter your PIN: ")

        if user_pin == self.pin:

            amount = float(input("Enter withdraw amount: "))

            if amount <= self.balance and amount > 0:
                self.balance -= amount
                print("Withdraw successful!")
                print("Remaining balance:", self.balance)

            else:
                print("Insufficient balance or invalid amount!")

        else:
            print("Invalid PIN!")


atm = AtmMachine()
