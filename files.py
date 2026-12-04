# "r" - Read - Default value. Opens a file for reading, error if the file does not exist

# "a" - Append - Opens a file for appending, creates the file if it does not exist

# "w" - Write - Opens a file for writing, creates the file if it does not exist

# "x" - Create - Creates the specified file, returns an error if the file exists
# Read - error if the file doesn't exist
# f is just a variable name for the open file. It's what you use to work with the file inside the with block.

import os

with open("names.txt") as f:
    print(f.read())

# Read Only Parts of the File reads the first 5 letters
with open("names.txt") as f:
  print(f.read(5))

# You can return one line by using the readline() method:
with open("names.txt") as f:
  print(f.readline())

# By calling readline() two times, you can read the two first lines:
with open("names.txt") as f:
  print(f.readline())
  print(f.readline())

# By looping through the lines of the file, you can read the whole file, line by line:

with open("names.txt") as f:
    for x in f:
        print(x)


with open("names.txt", "a") as f:
  f.write("\nNow the file has more content after appending !")
  f.write("\nGreat progress Encok  keep it up ")

# open and read the file after the appending:
with open("names.txt") as f:
  print(f.read())

 # To overwrite the existing content to the file, use the w parameter:
with open("names.txt", "w") as f:
  f.write("Woops! I have deleted the content!")

# open and read the file after the overwriting:
with open("names.txt") as f:
  print(f.read())


# This will create a new file:



# If the file already exist, an error will be raised.
# trying my knowledge on try and except
try:
    f = open("names_list.txt", "x")
    f.close()
    print("file has been created succesfully")

except FileExistsError:
    print("file already exist / error will be thrown")

if os.path.exists("names_list.txt"):
      os.remove("names_list.txt")
else:
    print("The file doesn't exist")



        

