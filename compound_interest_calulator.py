# Compound Interest Calculator

# Formula: A = P * (1 + R/100) ** T
# Compound Interest = A - P

# Get user input
principal = float(input("Enter the principal amount: "))
rate = float(input("Enter the annual interest rate (in %): "))
time = float(input("Enter the time in years: "))

# Calculate compound interest
amount = principal * (1 + rate / 100) ** time
compound_interest = amount - principal

# Display results
print("\n----- Compound Interest Details -----")
print(f"Principal Amount: {principal:.2f}")
print(f"Rate of Interest: {rate:.2f}%")
print(f"Time Period: {time:.2f} years")
print(f"Total Amount: {amount:.2f}")
print(f"Compound Interest: {compound_interest:.2f}")
