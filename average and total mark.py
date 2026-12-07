name=input("enter student name:")
maths=float(input("enter your maths mark:"))
chemistry=float(input("enter your chemistry marks:"))
physics=float(input("enter your physics maths:"))

total_marks=maths+chemistry+physics 
average_marks=(maths+chemistry+physics)/3
print("------Report------")
print(f"Your total marks is {total_marks}")
print(f"Your Average marks is {average_marks}")
