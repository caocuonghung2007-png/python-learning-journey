def get_grade(score):
    if score == 10:
        return "[A+] Perfect! Genius!"
    elif score >= 8:
        return "[A] Excellent!"
    elif score >= 7:
        return "[B] Good job!"
    elif score >= 5:
        return "[C] Passed. Keep trying."
    else:
        return "[F] Failed. See you next semester."
user_score = int(input("Enter your score (0-10)"))
grade = get_grade(user_score)
print("Your grade is: " + grade)