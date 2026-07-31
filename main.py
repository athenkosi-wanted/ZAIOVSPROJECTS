"""Main entry point for ATM system.
Handles user interaction, authentication, and banking operations such as
registration, login, withdrawals, deposits, statements, and EFT transfers.
"""

from account import Account
from transaction import Transaction


def main():
    """
    Start and run the ATM system.
    This function:
    - Displays the main menu (Register, Login, Exit)
    - Handles user input and validation
    - Calls appropriate Account methods for registration and login
    - Limits login attempts to 3 tries
    - Redirects authenticated users to the user menu
    """
    
    acc = Account()
    txn = Transaction()

    while True:
        print("\n=== PyBank ATM ===")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Select: ")

        if choice == "1":
            """
            Register a new user account.

            Validates:
            - Phone number must be 10 digits
            - Phone must not already exist
            - PIN must be 4–5 digits and match confirmation

            On success:
            - Creates account
            - Displays generated account number
            """
            phone = input("Phone (10 digits): ").strip()

            if len(phone) != 10 or not phone.isdigit():
                print("Invalid phone number.")
                continue

            if acc.phone_exists(phone):
                print("Phone already registered.")
                continue

            pin = input("Enter PIN (4-5 digits): ")
            confirm = input("Confirm PIN: ")

            if pin != confirm:
                print("PINs do not match.")
                continue

            if len(pin) not in [4, 5] or not pin.isdigit():
                print("Invalid PIN.")
                continue

            account_number = acc.register(phone, pin)

            if account_number is None:
                print("Phone already registered.")
            
            else:
                print("Account created!")
                print("Account Number:", account_number)
            

        elif choice == "2":
            """
            Handle user login.

            Allows up to 3 attempts to enter correct phone and PIN.
            On success:
            - Calls user_menu() for further actions
            On failure:
            - Displays error and eventually blocks access after 3 attempts
            """

            attempts = 0

            while attempts < 3:
                phone = input("Phone: ").strip()
                pin = input("PIN: ")

                user = acc.login(phone, pin)

                if user:
                    print("Login successful.")
                    user_menu(acc, txn, user)
                    break
                else:
                    print("Login failed.")
                    attempts += 1

            if attempts == 3:
                """Exit the ATM system."""

                print("Too many failed attempts.")

        elif choice == "3":
            print("Goodbye.")
            break                


def user_menu(acc, txn, user):
    """
    Display and handle actions for a logged-in user.

    Parameters:
    - acc (Account): Account management instance
    - txn (Transaction): Transaction handling instance
    - user (dict): Logged-in user data including phone, balance, and account number
    """

    phone = user["phone"]
    balance = float(user["balance"])
   
    while True:
        print("\n1. Withdraw")
        print("2. Deposit")
        print("3. View Statement")
        print("4. EFT Transfer")
        print("5. Logout")

        choice = input("Select: ")

        if choice == "1":
            """
            Withdraw money from the user's account.

            Validates:
            - Sufficient balance

            Updates:
            - Account balance
            - Transaction history
            """

            amount = float(input("Amount: "))

            if amount > balance:
                print("Insufficient funds.")
            else:
                balance -= amount
                acc.update_balance(phone, balance)
                txn.record(phone, "WITHDRAW", -amount, balance)
                print(f"New balance: R{balance:.2f}")
        
        elif choice == "2":
            """
            Deposit money into the user's account.

            Validates:
            - Amount must be positive

            Updates:
            - Account balance
            - Transaction history
            """

            amount = float(input("Amount: "))

            if amount <= 0:
                print("Invalid amount.")

            else:    
                balance += amount
                acc.update_balance(phone, balance)
                txn.record(phone, "DEPOSIT", amount, balance)
                print(f"New balance: R{balance:.2f}")

        elif choice == "3":
            """
            Display the user's transaction statement.

            Retrieves all transactions linked to the user's phone number
            and prints them in a readable format.
            """

            records = txn.get_statement(phone)

            if not records:
                print("No transactions found.")

            else:
                for r in records:
                    print(
                        f"{r['timestamp']} | {r['type']} | "
                        f"{r['amount']} | Balance: {r['balance']}"
                    )    
        
        elif choice == "4":
            """
            Perform an EFT (Electronic Funds Transfer).

            Validates:
            - Cannot transfer to own account
            - Recipient account must exist
            - Amount must be positive
            - Sufficient balance available

            Updates:
            - Sender and recipient balances
            - Records transaction for both parties
            """

            target_acc = input("Enter recipient account number: ").strip()
            amount = float(input("Enter amount: "))

            # Cannot send to yourself
            if target_acc == user["account_number"]:
                print("Cannot transfer to your own account.")
                continue

            # find recipient
            recipient = acc.get_account_by_number(target_acc)

            if not recipient:
                print("Recipient account not found.")
                continue

            if amount <= 0:
                print("Invalid amount.")
                continue

            if amount > balance:
                print("Insufficient funds.")
                continue
            

            
            # perform transfer
            acc.update_two_accounts(phone, target_acc, amount)
            balance -= amount
           

            # record transactions (both sides)
            txn.record(phone, "EFT_SENT", -amount, balance)
            txn.record(
                recipient["phone"],
                  "EFT_RECEIVED", 
                  amount, 
                  float(recipient["balance"]) + amount
            )

            print("Transfer successful.")
            print(f"New balance: R{balance:.2f}")


        elif choice == "5":
            """Log out the current user and return to main menu."""
            break


if __name__ == "__main__":
    """Run the ATM application when the script is executed directly."""
    main()










