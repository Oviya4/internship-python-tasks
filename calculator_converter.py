def arithmetic_menu():
    print("\n--- Arithmetic Calculator ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Choose operation (1-4): ").strip()
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter valid numbers.")
        return

    if choice == "1":
        print(f"Result: {a} + {b} = {a + b}")
    elif choice == "2":
        print(f"Result: {a} - {b} = {a - b}")
    elif choice == "3":
        print(f"Result: {a} * {b} = {a * b}")
    elif choice == "4":
        if b == 0:
            print("Error: Cannot divide by zero.")
        else:
            print(f"Result: {a} / {b} = {a / b}")
    else:
        print("Invalid operation choice.")


def currency_converter():
    # Sample fixed exchange rates relative to 1 USD (easy to update)
    rates_to_usd = {
        "USD": 1.0,
        "INR": 84.0,
        "EUR": 0.92,
        "GBP": 0.79,
        "JPY": 154.0,
    }

    print("\n--- Currency Converter ---")
    print("Supported currencies:", ", ".join(rates_to_usd.keys()))
    from_curr = input("From currency (e.g., INR): ").strip().upper()
    to_curr = input("To currency (e.g., USD): ").strip().upper()

    if from_curr not in rates_to_usd or to_curr not in rates_to_usd:
        print("Unsupported currency code.")
        return

    try:
        amount = float(input(f"Enter amount in {from_curr}: "))
        if amount < 0:
            print("Amount cannot be negative.")
            return
    except ValueError:
        print("Invalid amount! Please enter a number.")
        return

    amount_in_usd = amount / rates_to_usd[from_curr]
    converted = amount_in_usd * rates_to_usd[to_curr]
    print(f"{amount:.2f} {from_curr} = {converted:.2f} {to_curr}")


def unit_converter():
    print("\n--- Unit Converter ---")
    print("1. Length: Kilometers (km) <-> Miles (mi)")
    print("2. Weight: Kilograms (kg) <-> Pounds (lb)")
    print("3. Temperature: Celsius (°C) <-> Fahrenheit (°F)")

    choice = input("Choose conversion (1-3): ").strip()
    try:
        val = float(input("Enter value to convert: "))
    except ValueError:
        print("Invalid value! Please enter a number.")
        return

    if choice == "1":
        print(f"{val} km = {val * 0.621371:.4f} miles")
        print(f"{val} miles = {val / 0.621371:.4f} km")
    elif choice == "2":
        print(f"{val} kg = {val * 2.20462:.4f} lb")
        print(f"{val} lb = {val / 2.20462:.4f} kg")
    elif choice == "3":
        c_to_f = (val * 9 / 5) + 32
        f_to_c = (val - 32) * 5 / 9
        print(f"{val} °C = {c_to_f:.2f} °F")
        print(f"{val} °F = {f_to_c:.2f} °C")
    else:
        print("Invalid unit option.")


def main():
    while True:
        print("\n==========================================")
        print(" Interactive Calculator & Unit Converter")
        print("==========================================")
        print("1. Arithmetic Operations")
        print("2. Currency Conversion")
        print("3. Unit Conversion")
        print("4. Exit")

        option = input("Select an option (1-4): ").strip()
        if option == "1":
            arithmetic_menu()
        elif option == "2":
            currency_converter()
        elif option == "3":
            unit_converter()
        elif option == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()