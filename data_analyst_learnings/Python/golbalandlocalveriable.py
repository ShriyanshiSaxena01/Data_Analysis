# local variable is a variable that is defined inside a function and can only be accessed within that function.

# def my_function_1():
#     local_variable_X = "I am a local variable"
#     print(local_variable_X)  # This will work because the variable is defined within the function

# my_function_1()
# local_variable_X = "I am not a local variable" # this will not throw an error because the variable is defined outside of the function and is not being accessed within the function. but also not chnage the value of the local variable defined within the function.
# my_function_1()  # This will still work because the function has its own local variable



# global variable is a variable that is defined outside of any function and can be accessed from anywhere in the code.
global_variable_Y = 72
def my_function():
    global global_variable_Y  # Declare the variable as global
    global_variable_Y = 89  # This will change the value of the global variable
    print(global_variable_Y)  # This will work because the variable is defined as global and can be accessed from within the function
  

my_function()
global_variable_Y = 84
print(global_variable_Y)  # This will work because the variable is defined as global and can be accessed from anywhere in the code

