
import math

# Length conversion
def km_to_miles(km):
    return km / 1.609344

def miles_to_km(miles):
    return miles * 1.609344


# Weight conversion
def kg_to_pounds(kg):
    return kg / 0.45359237

def pounds_to_kg(pounds):
    return pounds * 0.45359237


# Temperature conversion
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5 / 9


# Input validation
def get_number(message):
    while True:
        try:
            number = float(input(message))
            if not math.isfinite(number):
                raise ValueError
            return number
        except ValueError:
            print("That is not a number. Try again.")


# Main program
def main():
    while True:
        print("\n=== Unit Converter ===")
        print("1. Kilometres to Miles")
        print("2. Kilograms to Pounds")
        print("3. Celsius to Fahrenheit")
        print("4. Miles to Kilometres")
        print("5. Pounds to Kilograms")
        print("6. Fahrenheit to Celsius")
        print("0. Exit")

        choice = input("Choose: ").strip()

        if choice == "1":
            km = get_number("Distance in km: ")
            print(f"{km:.2f} km = {km_to_miles(km):.2f} miles")

        elif choice == "2":
            kg = get_number("Weight in kg: ")
            print(f"{kg:.2f} kg = {kg_to_pounds(kg):.2f} pounds")

        elif choice == "3":
            c = get_number("Temperature in °C: ")
            print(f"{c:.2f} °C = {celsius_to_fahrenheit(c):.2f} °F")

        elif choice == "4":
            miles = get_number("Distance in miles: ")
            print(f"{miles:.2f} miles = {miles_to_km(miles):.2f} km")

        elif choice == "5":
            pounds = get_number("Weight in pounds: ")
            print(f"{pounds:.2f} pounds = {pounds_to_kg(pounds):.2f} kg")

        elif choice == "6":
            f = get_number("Temperature in °F: ")
            print(f"{f:.2f} °F = {fahrenheit_to_celsius(f):.2f} °C")

        elif choice == "0":
            print("Thank you for using Unit Converter!")
            break

        else:
            print("Invalid choice. Please choose from 0 to 6.")


if __name__ == "__main__":
    main()
