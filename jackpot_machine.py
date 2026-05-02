import random

def spin_row():
    symbols = ["🍎", "🍏", "🍌", "🍇", "🍍", "🍓", "🥜", "🍟", "🍪", "🍔"]
    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print(" | ".join(row))

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        print("🎉 JACKPOT! You got three in a row! 🎉")
        return bet * 5
    elif row[0] == row[1] or row[1] == row[2] or row[0] == row[2]:
        print("✨ Nice! You got two matching symbols! ✨")
        return bet * 2
    else:
        print("😞 No match, better luck next time!")
        return 0

def main():
    balance = 100

    print("***********************************")
    print("** Welcome to the Slot Machine **")
    print("Symbols: 🍎 🍏 🍌 🍇 🍍 🍓 🥜 🍟 🍪 🍔")
    print("***********************************")

    while balance > 0:
        print(f"\nCurrent balance: ${balance}")
        bet = input("Place your bet (or 'q' to quit): ")

        if bet.lower() == 'q':
            print("Thanks for playing! 👋")
            break

        if not bet.isdigit():
            print("❌ Please enter a valid number.")
            continue

        bet = int(bet)
        if bet > balance:
            print("❌ You cannot bet more than your current balance.")
            continue
        if bet <= 0:
            print("❌ Please enter a positive number.")
            continue

        balance -= bet
        row = spin_row()
        print_row(row)

        payout = get_payout(row, bet)
        balance += payout

    if balance <= 0:
        print("\n💀 Game over! You ran out of money.")

if __name__ == "__main__":
    main()
