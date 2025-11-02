student_list = ["Alice","Bob","Charlie","David","Eve"]
name_to_find = input("Who are you looking for? ")
found_student = False
for student in student_list:
    if student == name_to_find:
        print("Found " + student + " in the list!")
        found_student = True
        break

if found_student == False:
        print("Error: " + name_to_find + " is not in the list.")


