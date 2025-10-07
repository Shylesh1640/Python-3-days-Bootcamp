percentage = float(input("Enter your percentage: "))
if 75 <= percentage <= 100:
    grade = 'A'
elif 50 <= percentage < 75:
    grade = 'B'
elif 25 <= percentage < 50:
    grade = 'C'
elif 0 <= percentage < 25:
    grade = 'D'
else:
    grade = None
if grade:
    print("Your grade is:",grade)
else:
    print("Invalid percentage entered. Please enter a value between 0 and 100.")
