def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def celsius_to_kelvin(c):
    return c + 273.15

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

def kelvin_to_celsius(k):
    return k - 273.15


def convert_temperature():
    print("=" * 40)
    print("   Temperature Conversion Program")
    print("=" * 40)
    print("\nAvailable units:")
    print("  C - Celsius")
    print("  F - Fahrenheit")
    print("  K - Kelvin")

    while True:
        try:
            value = float(input("\nEnter the temperature value: "))
            break
        except ValueError:
            print("Invalid input! Please enter a numeric value.")

    while True:
        unit = input("Enter the unit (C / F / K): ").strip().upper()
        if unit in ['C', 'F', 'K']:
            break
        else:
            print("Invalid unit! Please enter C, F, or K.")


    if unit == 'C':
        celsius = value
        fahrenheit = celsius_to_fahrenheit(celsius)
        kelvin = celsius_to_kelvin(celsius)

    elif unit == 'F':
        celsius = fahrenheit_to_celsius(value)
        fahrenheit = value
        kelvin = celsius_to_kelvin(celsius)

    elif unit == 'K':
        celsius = kelvin_to_celsius(value)
        fahrenheit = celsius_to_fahrenheit(celsius)
        kelvin = value

    print("\n" + "=" * 40)
    print("         Conversion Results")
    print("=" * 40)
    print(f"  Celsius    : {celsius:.2f} °C")
    print(f"  Fahrenheit : {fahrenheit:.2f} °F")
    print(f"  Kelvin     : {kelvin:.2f} K")
    print("=" * 40)


convert_temperature()