i = 13
if (i == 13):
    if (i < 15):
        print("i is smaller than 15")
    if (i<13):
        print("i is smaller than 13 too")
    else:
        print("i is greater than 12 and smaller than 15")




n=int(input("Enter a number: "))
if n>0:
    if n==0:
        print("number is zero")
    else:
        print("number is positive")
else:
        print("number is negative")




medical_cause=input("Did you have a medical cause Y or N: ")
atten = int(input("Enter the attendance of the student: "))
if medical_cause == 'Y':
    print("You are allowed to sit in the exam")
else:
    if atten >= 75:
        print("You are allowed to sit in the exam")
    else:
        print("You are not allowed to sit in the exam")