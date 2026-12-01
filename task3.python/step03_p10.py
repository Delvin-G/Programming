member = input("Club member? (y/n): ")

if member.lower() == "y":
    grade = int(input("Grade: "))
    if grade == 12:
        print("Your price: $3")
    else:
        print("Your price: $5")
else:
    print("Your price: $8")
