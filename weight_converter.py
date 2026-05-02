#weight converter

weight = float(input("Enter weight: "))
unit = input("kilogram or pounds? (kg or l): ")
if unit == "kg":
    weight = weight * 2.20462
    unit = "lbs"
    print(f"Weight in pounds: {round(weight, 3)} {unit}")
elif unit == "l":
    weight = weight / 2.20462
    unit = "kg"
    print(f"Weight in kilograms: {round(weight, 3)} {unit}")
else:
    print("Unknown unit")