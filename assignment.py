
# Question 1
# Create and Write to a File

with open("student.txt", "w") as file:
    file.write("Name: Khadija Ejaz\n")
    file.write("Age: 21\n")
    file.write("City: Sheikhupura")

# Question 2
# Read the File


print("Using read()")
with open("student.txt", "r") as file:
    print(file.read())

print("Using readline()")
with open("student.txt", "r") as file:
    print(file.readline())

print("Using readlines()")
with open("student.txt", "r") as file:
    print(file.readlines())

# Question 3
# Append Data

with open("student.txt", "a") as file:
    file.write("\nCourse: Python Programming")

print("Updated File")
with open("student.txt", "r") as file:
    print(file.read())

# Question 4
# Handle Division Error

try:
    num1 = int(input("Enter First Number: "))
    num2 = int(input("Enter Second Number: "))
    print("Answer =", num1 / num2)

except ZeroDivisionError:
    print("Cannot divide by zero.")

# Question 5
# Handle Invalid Input


try:
    age = int(input("Enter Your Age: "))
    print("Age =", age)

except ValueError:
    print("Please enter a valid number.")

# Question 6
# Use else and finally

try:
    number = int(input("Enter Any Number: "))

except ValueError:
    print("Invalid Number")

else:
    print("Square =", number * number)

finally:
    print("Program Finished")


# Question 7
# Student Result Program

try:
    name = input("Enter Student Name: ")
    marks = int(input("Enter Obtained Marks: "))

    if marks < 0 or marks > 100:
        print("Invalid Marks")

    else:
        if marks >= 80:
            grade = "A"

        elif marks >= 70:
            grade = "B"

        elif marks >= 60:
            grade = "C"

        elif marks >= 50:
            grade = "D"

        else:
            grade = "Fail"

        print("Student Name:", name)
        print("Marks:", marks)
        print("Grade:", grade)

except ValueError:
    print("Marks should be numbers.")
