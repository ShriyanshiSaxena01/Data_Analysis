# function is a block of code that is designed to perform a specific task. It can take inputs, process them, and return an output. Functions help in organizing code, making it reusable, and improving readability. In Python, functions are defined using the `def` keyword followed by the function name and parentheses.


# def greet(name , lname):
#     print("Hello! Welcome to the world of Python functions." , name , lname)
#     print("Functions are a great way to organize your code and make it reusable.")

# greet("John" , "Doe")  # Calling the function with the argument "John Doe"
# greet("Alice", "Smith")  # Calling the function with the argument "Alice Smith"


# def add_numbers(num1, num2):
#     """This function takes two numbers as input and returns their sum."""
#     return num1 + num2

# c=add_numbers(5, 10)  # Calling the function with the arguments 5 and 10
# print("The sum of the two numbers is:", c)  # Output: The sum of the two numbers is: 15





# def greet(name = ""):
#     print("Hello! Welcome to the world of Python functions." , name)

# greet()    # Calling the function without any arguments, so it will use the default value for name
# greet("John")  # Calling the function with the argument "John"



# def greet(name = "" , city = "delhi"):
#     print("Hello! Welcome to the world of Python functions." , name , city)

# greet()    # Calling the function without any arguments, so it will use the default value for name
# greet("John")  # Calling the function with the argument "John"
# greet( city="New York", name= "Alice")  # Calling the function with the arguments "Alice" and "New York"


# lambda function is a small anonymous function that can take any number of arguments, but can only have one expression. It is defined using the `lambda` keyword followed by the arguments, a colon, and the expression. Lambda functions are often used for short, simple operations that can be defined in a single line of code.


add = lambda x, y: x + y  # Defining a lambda function that takes two arguments and returns their sum
result = add(5, 10)  # Calling the lambda function with the arguments