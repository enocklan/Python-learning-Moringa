#list of items in python
students_names =["John Doe", "John Doe", "Jane Smith", "Alice Johnson"]

print(set(students_names))  # This will print unique names from the list
print(students_names)

even_numbers ={2, 4, 4, 6, 8, 10, 12 ,12, 14} #this a set without using set word
print(even_numbers)

#this a tuple
student_age =(18,18, 20, 26)
print(student_age)  # This will print the tuple of duplicate student ages

print(set(student_age))  # This will print unique ages from the tuple

#dictionary in python

cars ={
    "model": "mercedes c200",
    "yom": 2022,
    "millage": 10000,
}
print(f"The year of manufacture of the car is {cars['yom']}.")  # This will print the year of manufacture of the car