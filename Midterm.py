# Question 1

def longest_word_ending_al(filename):
    longest_word = ""

    with open(filename, "r") as file:
        for line in file:
            words = line.split()

            for word in words:
                word = word.strip(".,!?;:\"()")

                if word.endswith("al"):
                    if len(word) > len(longest_word):
                        longest_word = word

    return longest_word

# Question 2

def is_valid_url(url):
    if type(url) != str:
        return False

    if url == "" or " " in url:
        return False

    if not url.startswith("http://") and not url.startswith("https://"):
        return False

    if "." not in url:
        return False

    parts = url.split("://", 1)
    if len(parts) != 2 or parts[1] == "":
        return False

    return True


# Question 6

import random

random_numbers = []

# Create list of 10 random numbers between 1 and 100
for i in range(10):
    random_numbers.append(random.randint(1, 100))

# Loop through the list using index to modify values
for i in range(len(random_numbers)):

    # If number is greater than 50, replace it with random number between 20 and 30
    if random_numbers[i] > 50:
        random_numbers[i] = random.randint(20, 30)

    # If number is lower than 50, replace it with "XX"
    elif random_numbers[i] < 50:
        random_numbers[i] = "XX"

# Question 8
def days_since_birthday(birthday):
    parts = birthday.split("-")
    birth_day = int(parts[0])
    birth_month = int(parts[1])
    birth_year = int(parts[2])

    current_year = 2026  # or use a fixed current year as learned in class

    # Count days for each full year between birth_year+1 and current_year-1
    total_days = 0

    for year in range(birth_year + 1, current_year):
        # Check if leap year
        if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
            total_days += 366
        else:
            total_days += 365

    return total_days