height=float(input("Enter your height:"))
weight=float(input("Enter your weight:"))
BMI=weight/(height/100)**2
print("this is your BMI",round(BMI,2))
if BMI<=18.4:
    print("You are under weight")
elif BMI<=24.9:
    print("You are healthy")
elif BMI<=29.9:
    print("You are over weight")
elif BMI<=34.9:
    print("you are severly over weight")
elif BMI<=39.9:
    print("you are obese")
else:
    print("you are severly obese")