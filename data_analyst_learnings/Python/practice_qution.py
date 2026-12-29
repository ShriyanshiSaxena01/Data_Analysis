
# 1. Python Basics, Variables & Data Types
# Simple
# 1. Write a program that stores your name, age, city, and course in separate variables and prints them.

# my_name="shriyanshi"
# my_age=20
# my_city="delhi"
# my_course="data analyst"


# print("My name is", my_name )
# print("My age is", my_age )
# print("My city is", my_city )
# print("My course is", my_course )

# ------------------------------------------------------------------------------------------------------------


# 2. Store two numbers in variables and print their sum, difference, and product.


# a=10
# b=5
# print("Sum:", a+b)
# print("Difference:", a-b)
# print("Product:", a*b)


# ------------------------------------------------------------------------------------------------------------


# Medium
# 3. Take the user's age and birth year as input and use both to print a short introduction.

# name = input("enter your name: ")
# age = int(input("enter your age: "))
# birth_year = int(input("enter your birth year: "))

# print(f"Hello, my name is {name}. I am {age} years old and I was born in {birth_year}.")


# ------------------------------------------------------------------------------------------------------------



# 4. Take two decimal numbers as input from the user and calculate their average.



# num1 = float(input("Enter the first decimal number: "))
# num2 = float(input("Enter the second decimal number: "))

# calculated_average = (num1 + num2) / 2

# print(f"The average of {num1} and {num2} is: {calculated_average}")


# ------------------------------------------------------------------------------------------------------------



# Hard
# 5. Create a Personal Information Program that asks the user to enter their name, age, height, city, and monthly income.


# print("Welcome to the Personal Information Program!")

# name = input("Please enter your name: ")
# age = int(input("Please enter your age: "))
# height = float(input("Please enter your height in meters (e.g., 1.75): "))
# city = input("Please enter your city: ")
# monthly_income = float(input("Please enter your monthly income: "))



# # Print the data type of each variable.

# print("\n--- Data Types ---")
# print(f"Data type of name: {type(name).__name__}")
# print(f"Data type of age: {type(age).__name__}")
# print(f"Data type of height: {type(height).__name__}")
# print(f"Data type of city: {type(city).__name__}")
# print(f"Data type of monthly_income: {type(monthly_income).__name__}")

# # Display all the information in a well-organized format.

# print("\n--- Personal Information ---")
# print(f"Name: {name}")
# print(f"Age: {age}")
# print(f"Height: {height} meters")
# print(f"City: {city}")
# print(f"Monthly Income: ₹{monthly_income:.2f}")







# ---------------------
# 2. Type Conversion, Input & Operators
# Simple ---------------------------------------------------------------------------------------




# 1. Take two numbers as input from the user and calculate their addition.

# num1= float(input("Enter the first number: "))
# num2= float(input("Enter the second number: "))
# sum = num1+num2
# print("The sum of", num1, "and", num2, "is:", sum)

# ------------------------------------------------------------------------------------------------------------



# 2. Take one number as input from the user and check whether it is even or odd.


# num1 = int(input("Enter a number: "))

# if num1%2==0:
#     print(num1, "is an even number.")
# else:
#     print(num1, "is an odd number.")


# ------------------------------------------------------------------------------------------------------------



# Medium
# 3. Take marks for three subjects as input from the user and calculate the total marks and percentage.



# num1 = float(input("Enter marks for subject 1: "))
# num2 = float(input("Enter marks for subject 2: "))  
# num3 = float(input("Enter marks for subject 3: "))

# total_marks = num1 + num2 + num3
# percentage = (total_marks / 300) * 100

# print(f"Total Marks: {total_marks}")
# print(f"Percentage: {percentage:.2f}%")




# 4. Take seconds as input from the user and convert them into minutes and remaining seconds.





# Hard
# 5. Create a Shopping Bill Calculator that asks the user to enter the product price, quantity, and discount percentage.
# - Calculate the total price before discount.
# - Calculate the discount amount.
# - Calculate the final bill after applying the discount.
# - Display all the details in a well-organized format.