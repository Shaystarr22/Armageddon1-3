from datetime import date

def calculate_age(birth_year, birth_month, birth_day):
    today = date.today()
    age = today.year - birth_year

    if (today.month, today.day) < (birth_month, birth_day):
        age -= 1

    return age

def main():
    print("=== Age Calculator ===")

    year = int(input("Enter your birth year (e.g., 1979): "))
    month = int(input("Enter your birth month (1-12): "))
    day = int(input("Enter your birth day (1-31): "))

    age = calculate_age(year, month, day)

    print(f"\nYou are approximately {age} years old.")

if __name__ == "__main__":
    main()
