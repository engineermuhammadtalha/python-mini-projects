#credit card validator  

# 1. remove any '-' or ''
# 2. add all digits in the odds places from right to left
# 3. double every second digit from right to left
#   (if result is a two digit number, add the digits to get a single digit number)
# 4. sum the totals of steps 2 and 3
# 5. if sum is divisible bt 10, the credit card # is valid





# Credit Card Validator using Luhn Algorithm

# Initialize totals
sum_odd_digits = 0
sum_even_digits = 0
total = 0

# Step 1: Input and cleanup
card_number = input("Enter a credit card number: ")
card_number = card_number.replace("-", "").replace(" ", "")  # Remove '-' and spaces
card_number = card_number[::-1]  # Reverse the string

# Step 2: Add digits in odd places
for x in card_number[::2]:
    sum_odd_digits += int(x)

# Step 3: Double every second digit and adjust if needed
for x in card_number[1::2]:
    x = int(x) * 2
    if x >= 10:
        sum_even_digits += (x - 9)  # Shortcut instead of 1 + (x % 10)
    else:
        sum_even_digits += x

# Step 4: Total sum
total = sum_odd_digits + sum_even_digits

# Step 5: Validation check
if total % 10 == 0:
    print("✅ Valid credit card number")
else:
    print("❌ Invalid credit card number")
