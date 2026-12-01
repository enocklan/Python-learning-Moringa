names =["Enock","jack","james","joseph"]

student_name = str(input("Enter your name: "))
age = int(input("Enter your age: "))
mpesa_balance = int(input("Enter your mpesa balance: "))

if student_name in names and age >= 18 and mpesa_balance >= 1000:
    print(f"Hello {student_name}, you are eligible for a student loan")
else:
    print(f"Hello {student_name}, you are not eligible for a student loan")