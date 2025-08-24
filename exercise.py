# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

# def check_letter():
#     input_letter = input("Enter a letter (a-z or A-Z): ").strip()
#     if len(input_letter) != 1 or not input_letter.isalpha():
#         print("Invalid input. Please enter a single alphabetical letter.")
#         return
#     letter = input_letter.lower()
#     vowels = 'aeiou'
#     if letter in vowels:
#         print(f"The letter {input_letter} is a vowel.")
#     else:
#         print(f"The letter {input_letter} is a consonant.")

# # Call the function
# check_letter()

# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    x = int(input("Please enter your age: "))
    if x < 0:
        print("Invalid age. Age cannot be negative.")
    elif x >= 18:
        print("You are old enough to vote.")
  
# Call the function
    # check_voting_eligibility()


    # Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

    def calculate_dog_years():
    # Your control flow logic goes here
     x = int(input("Input a dog's age: "))
    dogYears = 0
    for year in range(x+1):
        if year <= 2 and year > 0:
            dogYears += 10
        else:
            dogYears += 7
    print(f"The dog's age in dog years is {dogYears}.")
# Call the function
# calculate_dog_years()
def weather_advice():
    # Your control flow logic goes here
    isCold = input("is it cold outside (yes/no): ")
    isRaining = input("is it raining outside (yes/no): ")
    if(isCold=="yes"):
        isCold=True
    else:
        isCold=False
    if(isRaining=="yes"):
        isRaining=True
    else:
        isRaining=False
    if(isCold and isRaining):
        print("Wear a waterproof coat.")
    elif(isCold and not isRaining):
        print("Wear a warm coat.")
    elif(not isCold and isRaining):
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")
# Call the function
# weather_advice()
def fizz_buzz():
    # Your loop and condition logic goes here
    for i in range(1,51):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
        elif i % 3 == 0:
            print("Fizz")
        elif i % 5 == 0:
            print("Buzz")
# Call the function
# fizz_buzz()
def determine_season():
    # Your control flow logic goes here
    month = input("Enter the month of the year (Jan - Dec):")
    day = input("Enter the day of the month:")
    winter = "Dec 21 - Mar 19"
    spring = "Mar 20 - Jun 20"
    summer = "Jun 21 - Sep 21"
    fall = "Sep 22 - Dec 20"
# Call the function
determine_season()
