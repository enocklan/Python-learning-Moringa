# 1)perform a task
def greet(first_name, last_name):
    print(f"Hi {first_name}  {last_name}!")
    print("Welcome Aboard")


greet("Enock", "Langat")
# greet("Kelvin")

# calculate and return a value


def increment(number, by=3):
    return number + by


print(increment(2, 15))

# It is a custom Python function that takes any amount of numbers and multiplies them all together.


def multiply(*numbers):
    total = 1
    for number in numbers:
        total *= number
    return total


print(multiply(2, 3, 4, 5))


# saving user data as dictionary

def save_user(**user):
    print(user)


save_user(id=1, name="Enock", age=22)


# global and local variable for a function

message = "a"  # global variable


def greet(name):
    message = "b"  # local variable to the function greet


    print(message) #print  local variable 


greet("mosh")
print(message) #prints global variable 
