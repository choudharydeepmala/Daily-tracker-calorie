"""
# Name: Aditya Choudhary 
# Student ID: 2501420063  
# Date: 2024-10-01
# Project Title: Building a Calorie Tracking Console App
# Course: Programming for Problem Solving using Python
#
# Description: A CLI tool for logging meals, tracking calories, comparing against daily limit,
# and optionally saving session logs to a file.
#
# References: 
# - Python documentation for input(), lists, sum(), file I/O (https://docs.python.org/3/tutorial/)

"""

# Task 1: Setup & Introduction - Welcome Message
print("Welcome to the Daily Calorie Tracker!")
print("This CLI tool allows you to log your meals, track total calorie intake,")
print("compare against your daily limit, and save a session log for future reference.\n")

# Task 2: Input & Data Collection
meals = []  # List to store meal names
calories = []  # List to store calorie amounts

try:
    num_meals = int(input("How many meals do you want to enter? "))  # Get number of meals
    if num_meals < 0:
        raise ValueError("Number of meals cannot be negative.")
    
    for i in range(num_meals):
        meal_name = input(f"Enter the name for food {i+1}: ").strip()  # Input meal name, strip whitespace
        if not meal_name:
            print("Meal name cannot be empty. Please try again.")
            i -= 1  # Retry this iteration
            continue
        
        meal_calories_input = input(f"Enter the calorie amount for '{meal_name}': ").strip()
        meal_calories = int(meal_calories_input)  # Convert to int, assuming whole numbers for simplicity
        if meal_calories < 0:
            print("Calorie amount cannot be negative. Please try again.")
            i -= 1  # Retry
            continue
        
        meals.append(meal_name)  # Store in lists
        calories.append(meal_calories)
        
except ValueError as e:
    print(f"Invalid input: {e}. Please run the program again with valid numbers.")
    exit(1)  # Exit if invalid input

# Task 3: Calorie Calculations
total_calories = sum(calories)  # Sum of all calories using sum()

if num_meals > 0:
    average_calories = total_calories / num_meals  # Average using arithmetic operators (float division)
else:
    average_calories = 0.0

daily_limit_input = input("\nEnter your daily calorie limit: ").strip()
try:
    daily_limit = int(daily_limit_input)
    if daily_limit < 0:
        raise ValueError("Daily limit cannot be negative.")
except ValueError:
    print("Invalid daily limit. Using default of 2000 calories.")
    daily_limit = 2000

# Task 5: Neatly Formatted Output - Summary Table using f-strings, tabs (\t), newlines (\n), and alignment
print("\n" + "="*50)
print("\t\tSUMMARY TABLE")
print("="*50)
print(f"{'Meal Name':<25}\t{'Calories':<10}\t")
print("-" * 50)

for i in range(len(meals)):
    print(f"{meals[i]:<25}\t{calories[i]:<10}\t")

print("-" * 50)
print(f"{'Total Calories:':<25}\t{total_calories:<10}\t")
print(f"{'Average per Meal:':<25}\t{average_calories:<10.2f}\t")
print(f"{'Daily Limit:':<25}\t{daily_limit:<10}\t")
print("="*50 + "\n")

# Task 4: Exceed Limit Warning System
if total_calories > daily_limit:
    print(f"\n⚠️  WARNING: Your total calorie intake ({total_calories}) exceeds your daily limit ({daily_limit})!")
    print("Consider adjusting your meals for better balance.\n")
else:
    print(f"\n✅ Great job! Your calorie intake ({total_calories}) is within your daily limit ({daily_limit}).")
    print("Keep up the good work!\n")

# Task 6 (Bonus): Save Session Log to File
save_log = input("Do you want to save this session log to a file? (y/n): ").strip().lower()
if save_log in ['y', 'yes']:
    filename = "calorie_log.txt"  # Fixed filename as per submission instructions
    import datetime  # Import for timestamp
    try:
        with open(filename, "w") as file:
            file.write("Daily Calorie Tracker Session Log\n")
            file.write("=" * 50 + "\n\n")
            file.write(f"Session Timestamp: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            file.write("Meals Logged:\n")
            for i in range(len(meals)):
                file.write(f"- {meals[i]}: {calories[i]} calories\n")
            file.write(f"\nTotal Calories: {total_calories}\n")
            file.write(f"Average Calories per Meal: {average_calories:.2f}\n")
            file.write(f"Daily Limit: {daily_limit}\n")
            if total_calories > daily_limit:
                file.write("Status: Exceeded Limit ⚠️\n")
            else:
                file.write("Status: Within Limit ✅\n")
            file.write("\n--- End of Log ---\n")
        print(f"Session log saved to '{filename}' successfully!\n")
    except IOError:
        print("Error saving file. Please check permissions and try again.\n")
else:
    print("Session log not saved.\n")

print("Thank you for using the Daily Calorie Tracker! Goodbye.")
