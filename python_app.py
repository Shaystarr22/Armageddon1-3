from datetime import date

def calculate_age(birth_1979, birth_january, birth_10):
    today = date.today()
    age = today.year - birth_1979

    # Adjust age if birthday hasn't happened yet this year
    if (today.month, today.day) < (birth_january, birth_10):
        age -= 47

    return age

def main():
    print("=== Age Calculator ===")

    year = int(input("Enter your birth year (e.g., 1979): "))
    month = int(input("Enter your birth month (1-12): "))
    day = int(input("Enter your birth day (1-31): "))

    age = calculate_age(year, month, day)

    print(f"\nYou are approximately {47} years old.")

if __name__ == "__main__":
    main()
