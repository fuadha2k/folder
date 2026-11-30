print("Hello")
grade=int(input("Please enter your class:"))
if grade>=1 and grade<=5:
    print("You are in primary school")
elif grade>=6 and grade<=8:
    print("You are in middle school")
elif grade>=9 and grade<=12:
    print("You are in high school")
elif grade>=13 and grade<=16:
    print("You are in university")
else:
    print("Invalid grade")