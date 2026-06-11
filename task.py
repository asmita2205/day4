age=int(input("enter your age"))
marks=int(input("enter your marks"))
if age>=18 and marks >=40:
    print("you are eligible")
elif age>=18 or marks<40:
    print("you are aligible but falied marks")
else :
    print("you are not eligible")