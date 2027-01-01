emp_name = input("Enter your name:")
workinghrs = int(input("Enter your per day working hours:"))
noworking = int(input("Enter your number of working days:"))
payph= int(input("Enter your payment per hours:"))
totalwh = workinghrs * noworking
salary = totalwh * payph
average = salary / noworking
tax =  (salary*5 )/ 100
saldec = salary - tax

print("\n------ Employee salary details-------")
print("Employee Name:",emp_name)
print("working hours per day :", workinghrs)
print("No of working days:",noworking)
print("Pay per hours:",payph)
print("Total working hours:",totalwh)
print("Salary :", salary)
print("Average daily salary:", average)
print("Salary after deduction:",saldec)
 