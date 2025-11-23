print("=== Problem 4: Temperature Converter ===")
print("1. Celsius to Fahrenheit")
print("2. Celsius to Kelvin")
print("3. Fahrenheit to Celsius")
print("4. Fahrenheit to Kelvin")
print("5. Kelvin to Celsius")
print("6. Kelvin to Fahrenheit")

choice = int(input("Enter choice: "))
temp = float(input("Enter temperature: "))

if choice == 1:
    result = (temp * 9/5) + 32
elif choice == 2:
    result = temp + 273.15
elif choice == 3:
    result = (temp - 32) * 5/9
elif choice == 4:
    result = (temp - 32) * 5/9 + 273.15
elif choice == 5:
    result = temp - 273.15
elif choice == 6:
    result = (temp - 273.15) * 9/5 + 32
else:
    result = 0
    print("Invalid choice")

