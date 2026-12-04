def fizz_buzz(input):
    if input % 3 == 0 and input % 5 == 0:
        result = "FizzBuzz"
    elif input % 3 == 0:
        result = "Fizz"
    elif input % 5 == 0:
        result = "Buzz"
    else:
        result = str(input)
    return result


user_input = input("enter your number:")

try:
    input = int(user_input)
    print(fizz_buzz(input))
except ValueError:
    print("please enter a valid number ")
