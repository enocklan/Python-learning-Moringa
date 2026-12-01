


x = str(4)
y = int(5)
z = float(7)
age=23

student_name ="enock"
is_present = True
mpesa_balance =200

print(x)
print(y)
print(z)
print(mpesa_balance)

print(type(x))
print(type(y))
print(type(z))
print(student_name) 

print(f"Good morning {student_name}, happy Birthday! you just turned {age}")

#loans terms  for lending students loans
# 1) must be above 18yrs
# 2) must have a saving balance of kesh 1000 and above 


if age >=18 and mpesa_balance >= 1000:
    print( f"You are eligible for a student loan")
    
else:
    print(f"You are not eligible for a student loan")

