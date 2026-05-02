# file: basic_banking.py
import sys
from datetime import datetime

class Account:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self.balance = float(balance)
        self.transactions = []  # tuples (time, type, amount, balance)

    def _record(self, ttype, amount):
        self.transactions.append((datetime.now().isoformat(), ttype, amount, self.balance))

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.balance += amount
        self._record("deposit", amount)

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.balance:
            raise ValueError("Insufficient funds.")
        self.balance -= amount
        self._record("withdraw", amount)

    def get_balance(self):
        return self.balance

    def show_transactions(self):
        for t in self.transactions:
            print(f"{t[0]} | {t[1]:8} | {t[2]:8.2f} | bal: {t[3]:8.2f}")

def main():
    print("=== Basic Banking ===")
    name = input("Account owner name: ").strip() or "Guest"
    acct = Account(name, 0.0)
    menu = """\nChoose:
1) Deposit
2) Withdraw
3) Balance
4) Transactions
5) Exit
> """
    while True:
        choice = input(menu).strip()
        try:
            if choice == "1":
                amt = float(input("Amount to deposit: "))
                acct.deposit(amt)
                print(f"Deposited {amt:.2f}")
            elif choice == "2":
                amt = float(input("Amount to withdraw: "))
                acct.withdraw(amt)
                print(f"Withdrew {amt:.2f}")
            elif choice == "3":
                print(f"Balance: {acct.get_balance():.2f}")
            elif choice == "4":
                acct.show_transactions()
            elif choice == "5":
                print("Bye.")
                break
            else:
                print("Invalid choice.")
        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
