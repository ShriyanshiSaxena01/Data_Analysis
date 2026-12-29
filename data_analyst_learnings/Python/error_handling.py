# error handling in python

# its important to handle errors in your code to prevent it from crashing and to provide meaningful feedback to the user. Python provides several ways to handle errors, including try-except blocks, raising exceptions, and using finally clauses.


print("initializing error handling examples")


a = int(input("Enter a number: \n"))
b = int(input("Enter another number: \n"))

#try and except is a keyword 

# -----------------------------
# try:
    # Risky code
# except ValueError:
#     print("Enter a valid number")

# except ZeroDivisionError:
#     print("Division by zero is not allowed")

# -----------------------------

# try:
#     # Risky code

# except Exception as e:
#     print("Some error occurred")
#     print(e)

# finally:
#     print("I will always run")

# -----------------------------

# try:
#     # Risky code

# except ValueError:
#     print("Invalid value")

# except ZeroDivisionError:
#     print("Cannot divide by zero")

# except Exception as e:
#     print("Some other error occurred")
#     print(e)

# finally:
#     print("Thank you")

# -----------------------------

try:
    result = a / b
    print("The result of the division is: ", result)
except Exception as e: 
     #exception is a built-in class that is the base class for all built-in exceptions except for system-exit exceptions. It can be used to catch any exception that occurs in the try block.
     # e is a variable that will hold the exception object that was raised. You can use this variable to access information about the exception, such as its type and message.
 print("Error: ", e)

print("This line will be executed if an error occurs above.")

