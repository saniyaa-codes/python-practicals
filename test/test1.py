name = input("Enter your name:")
roll_no = int(input("Enter your roll no:"))
maths = int(input("Enter your maths marks:"))
english = int(input("enter your english marks:"))
cs = int(input("Enter your cs marks:"))
total = maths + english + cs
average = (maths + english + cs)/3
percentage = (total/300) * 100
if maths >= english and maths >= cs:
    high = maths
elif english >=  maths and english >= cs:
    high = english
else:
    high = cs
if maths <= english and maths <= cs:
    low = maths
elif english <=  maths and english <= cs:
    low = english
else:
    low = cs

difference = high - low
print("\n-------RESULT--------")
print("Maths:",maths)
print("English:",english)
print("CS:",cs)
print("Total :",total)
print("Average:",average)
print("Percentage:",percentage)
print("Difference:",difference)

