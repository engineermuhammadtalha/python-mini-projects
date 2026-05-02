menu = { "Popcorn": 5.00,
         "Soda": 3.00, 
         "Candy": 2.50,
         "Hot Dog": 4.00,
         "Nachos": 4.50}

cart = []
total = 0

print("Welcome to the Movie Theater Concession Stand!")
print("Here is our menu:")
for key, value in menu.items():
    print(f"{key}: ${value:.2f}")

while True:
    item = input("Please enter an item to add to your cart (or type 'done' to finish): ")
    if item.lower() == 'done':
        break
    elif item in menu:
        cart.append(item)
        total += menu[item]
        print(f"{item} added to cart. Current total: ${total:.2f}")
    else:
        print("Sorry, we don't have that item. Please choose from the menu.")

        print("------your order------")
        for food in cart:
            total += menu.get(food)
            print(food , end=" ")

            print()
        print(f"Total: ${total:.2f}")