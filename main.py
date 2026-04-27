from services import atm_logic
from utils import helpers

def atm_menu():
    while True:
        helpers.print_line()
        print("🏧 ATM MACHINE")
        helpers.print_line()

        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. View Statement")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))
        except:
            print("❌ Invalid input")
            continue

        #* CHECK BALANCE
        if choice == 1:
            balance = atm_logic.get_balance()
            print(f"💰 Current Balance: {helpers.format_currency(balance)}")

        #? DEPOSIT
        elif choice == 2:
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount <= 0:
                    print("❌ Enter positive amount")
                    continue

                atm_logic.deposit(amount)
                print("✅ Deposit successful")

            except:
                print("❌ Invalid input")

        #! WITHDRAW
        elif choice == 3:
            try:
                amount = float(input("Enter amount to withdraw: "))

                result = atm_logic.withdraw(amount)

                if result == "Success":
                    print("✅ Withdrawal successful")
                elif result == "Insufficient":
                    print("❌ Insufficient balance")
                else:
                    print("❌ Invalid amount")

            except:
                print("❌ Invalid input")

        # STATEMENT
        elif choice == 4:
            transactions = atm_logic.get_statement()

            if not transactions:
                print("📭 No transactions found")
            else:
                print("\n📄 Transaction History:\n")
                for t in transactions:
                    print(f"{t['date']} | {t['type']} | ₹{t['amount']}")

        # EXIT
        elif choice == 5:
            print("🙏 Thank you for using ATM")
            break

        else:
            print("❌ Invalid choice")

# RUN PROGRAM
atm_menu()