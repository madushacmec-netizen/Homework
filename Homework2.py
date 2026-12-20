import keyword

# 1. Ask three questions and store answers in well-named variables
user_name = input("What is your name? ")
main_goal = input("What is your main goal? ")
target_timeframe = input("When do you want to achieve this goal? ")

# 2. Print a tidy goal plan using \n, multiple values, and end=
print("\n--- YOUR PERSONAL GOAL PLAN ---")
print("Name:", user_name, "\nGoal:", main_goal)

print("Target Date:", end=" ")
print(target_timeframe)

# 3. Ask Python to list the words it has reserved for itself (keywords)
print("\n--- PYTHON RESERVED KEYWORDS ---")
print(keyword.kwlist)
