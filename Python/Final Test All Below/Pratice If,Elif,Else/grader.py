score = int(input("Enter your score (0-10)"))

if score == 10:
    print("[A+] Perfect! Genius!")
elif score >= 8 :
    print("[A] Excellent!")
elif score >= 7:
    print("[B] Good job!")
elif score >= 5:
    print("[C] Passed. Keep trying")
else:
    print("[F]Failed. See you next semester")

