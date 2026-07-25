from converter import celsius_to_fahrenheit

def main():
    try:
        celsius = float(input("Введіть температуру в °C: "))
        fahrenheit = celsius_to_fahrenheit(celsius)
        print(f"Результат: {celsius}°C = {fahrenheit:.2f}°F")
    except ValueError:
        print("Помилка: введіть числове значення.")

if __name__ == "__main__":
    main()
