# temperature conversion
unit = input("Enter the unit you want to convert from (C/F): ")
temp = float(input("Enter the temperature value: "))

if unit == 'C':
    converted_temp = (temp * 9/5) + 32
    print(f"{temp}°C is {converted_temp}°F")
elif unit == 'F':
    converted_temp = (temp - 32) * 5/9
    print(f"{temp}°F is {converted_temp}°C")
else:
    print("Invalid unit. Please enter 'C' for Celsius or 'F' for Fahrenheit.")