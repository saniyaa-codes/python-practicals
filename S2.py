#datatypes 
#object
#keywords is, and, 
#operators
#type casting
#input
#Q1
num1 = int(input("enter the 1st no:"))
num2 = int(input("enter the 2nd no:"))
sum= (num1 + num2)
print("The sum of two number is :",sum)

#Q2
num1 = int(input("enter the 1st no:"))
num2 = int(input("enter the 2nd no:"))
sum= (num1 + num2)
sub = (num1 - num2)
mul = (num1 * num2)
div = (num1 / num2)
print("The Addition of two number is :",sum)
print("The Subtraction of two number is :",sub)
print("The Multiplication  of two number is :",mul)
print("The Division of two number is :",div)

#Q3
len = float(input("enter the length of rectangle:"))
bre = float(input("enter the breadth of rectangle:"))
area = len * bre
print("The area of rectangle is :", area)

#Q4
p_a = int(input("Enter the principal amount:"))
roi = int(input("Enter the rate of interest:"))
time = int(input("Enter the duration of loan:"))
s_i = (p_a * roi * time) / 100
print("The simple interest is:", s_i)

#Q5
num = int(input("Enter a number:"))
if num % 2 == 0 :
    print("The num entered is Even")
else:
    print("The num entered is Odd")

#Q6
num1 = int(input("Enter a integer:"))
num2 = float(num1)
print(num1,type(num1))
print(num2, type(num2))

#Q7
maths = int(input("Enter maths marks:"))
English = int(input("Enter English marks:"))
cs = int(input("Enter CS marks:"))
total = maths + English + cs
Average = (maths+English+cs)/3
print("--------Result--------")
print("Maths:",maths)
print("Englisg:",English)
print("CS:",cs)
print("Total:",total)
print("Average:",Average)


#Q8
Celci = int(input("Enter Temperature in Celcius:"))
fahren = (Celci * 9/5) + 32
print(f"{Celci} degree Celcius = {fahren} degree Fahrenheit")

#Q9
int = 12
float = 2.8
string = "riya"
Boolean = True
Complex =  3+4j
print(type(int))
print(type(float))
print(type(string))
print(type(Boolean))
print(type(Complex))

#Q10
num1= int(input("Enter the 1st no:"))
num2 = int(input("Enter the 2nd no:"))
print("num1 > num2:",num1>num2)
print("num1 < num2:",num1 < num2)
print("num1 == num2:", num1 == num2)
print("num1 != num2:", num1 != num2)

#Q11
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

c = a
a = b
b = c

print("After swapping:")
print("First number =", a)
print("Second number =", b)


#Q12
sec = int(input("Enter time in seconds: "))

min = sec // 60
rem = sec % 60

print(sec, "seconds =", min, "minutes and", rem, "seconds")





float1=float(input("enter 1st float no:"))
float2=float(input("enter 2nd float no:"))
average = (float1 + float2) / 2
print("The average of float is:",average)


