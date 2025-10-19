#Write a program to calculate the BMI of a person?
weight=float(input("Enter your weight in kg: "))
height=float(input("Enter your height in meters: "))
bmi=weight/(height**2)
if bmi>=18.5 and bmi<=24.9:
    print("Normal weight.")
elif bmi>=15.0 and bmi<=29.9:
    print("Over weight.")
elif bmi>=30.0 and bmi<=34.9:
    print("Obesity class 1.")
elif bmi>=35.0 and bmi<=39.9:
    print("Obesity class 2.")
else:
    print("Obesity class 3.")