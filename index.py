


x = str(4)
y = int(5)
z = float(7)
age=23

student_name = str(input("Enter your name: "))
mpesa_balance = int(input("Enter your mpesa balance: "))

is_present = True



print(x)
print(y)
print(z)


print(type(x))
print(type(y))
print(type(z))
print(student_name) 


print(f"Good morning {student_name}, happy Birthday! you just turned {age}")

#loans terms  for lending students loans
# 1) must be above 18yrs
# 2) must have a saving balance of kesh 1000 and above 


if age >=18 and mpesa_balance >= 1000:
    print( f"Hello {student_name}, you are eligible for a student loan")
    
else:
    print(f"Hello {student_name}, you are not eligible for a student loan")