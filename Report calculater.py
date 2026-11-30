print("Hello")
english=int(input("Please enter the mrks you obtained in English from 100:"))
maths=int(input("Please enter the mrks you obtained in Maths from 100:"))
urdu=int(input("Please enter the mrks you obtained in Urdu from 100:"))
science=int(input("Please enter the mrks you obtained in Science from 100:"))
geography=int(input("Please enter the mrks you obtained in Geography from 100:"))
history=int(input("Please enter the mrks you obtained in History from 100:"))
islamiat=int(input("Please enter the mrks you obtained in Islamiat from 100:"))
arts=int(input("Please enter the mrks you obtained in Arts from 100:"))
total_marks=english+maths+urdu+science+geography+history+islamiat+arts
print("Your total marks are:",total_marks)
if total_marks>=400:
    print("You have passed")
else:
    print("You have failed")
if total_marks>800:
    print("Invalid marks")
average=total_marks/8
print("Your average marks are:",average)