# file handling in Python
from pathlib import Path

a = "Hello, World!"



# write()

# this is a way of writing a string to a file in Python. The `open()` function is used to open a file, and the mode "w" indicates that we want to write to the file. The `write()` method is then used to write the string to the file, and finally, the `close()` method is called to close the file and save the changes.


# file_path = Path(__file__).with_name("example.txt")
# with open(file_path, "w") as file:
#     file.write(a)



# print("Data successfully written to the file!")



# read()

# this is a way of reading the contents of a file in Python. The `open()` function is used to open the file in read mode ("r"), and the `read()` method is called to read the entire contents of the file into a string variable. Finally, the `close()` method is called to close the file.



# file_path = Path(__file__).with_name("example.txt")
# with open(file_path, "r") as file:
#     content = file.read()
# print(content)




# readlines()

# this is a way of reading the contents of a file line by line in Python. The `open()` function is used to open the file in read mode ("r"), and the `readlines()` method is called to read all the lines of the file into a list variable. Finally, the `close()` method is called to close the file.


# file_path = Path(__file__).with_name("example.txt")
# with open(file_path, "r") as file:
#     content = file.readlines()
# print(content)


# append()

# this is a way of appending a string to the end of a file in Python. The `open()` function is used to open the file in append mode ("a"), and the `write()` method is called to write the string to the end of the file. Finally, the `close()` method is called to close the file and save the changes.

# a1 = "This is an appended line."

# file_path = Path(__file__).with_name("example.txt")
# with open(file_path, "a") as file:
#     file.write(a1 + "\n")
# file.close()



# with statement

# The `with` statement is a way of handling file operations in Python that automatically takes care of closing the file after the block of code is executed. This is useful because it ensures that the file is properly closed even if an error occurs during the file operation.


a2="This is another appended line88."
with open(Path(__file__).with_name("example.txt"), "a") as f:
    f.write(a2 + "\n")