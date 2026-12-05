# dictionaries is a data structure in Python that allows you to store key-value pairs. Each key is unique and is used to access the corresponding value. Dictionaries are mutable, meaning you can change their contents after creation.
# example of a dictionary
# my_dict = {"name": "John", "age": 30, "city": "New York"}
# accessing values in a dictionary
# my_dict is a key-value pair, where "name" is the key and "John" is the value. We can access the value by using the key.
# print(my_dict["name"])  # Output: John


# data structure in python is a way of organizing and storing data in a computer so that it can be accessed and modified efficiently. Python provides several built-in data structures, such as lists, tuples, sets, and dictionaries, each with its own characteristics and use cases.


student = {
    "name": "John",
    "city": "New York",
    "age": 30,
    "company": "ABC Corp",
    "is_student": True,
}

print(student)  # Printing the dictionary
print(student["name"])  # Accessing the value of the key "name"


# in this key is  name, city, age, company, is_student and value is John, New York, 30, ABC Corp, True. We can access the value by using the key.


# updating values in a dictionary
student["age"] = 31  # Updating the value of the key "age"
print(student["age"])  # Output: 31


# methods in dictionaries
# we can also use the get() method to access the value of a key. The get() method returns None if the key is not found in the dictionary, whereas using square brackets will raise a KeyError.
print(student.get("name"))  # Output: John
print(student.get("namee", "Key not found"))  # Output: Key not found

student.pop("city")  # Removing the key-value pair with the key "city"
print(student)  # Printing the dictionary after removing the key-value pair


student["class"] = "Data Analyst"  # Adding a new key-value pair to the dictionary
print(student)  # Printing the dictionary after adding a new key-value pair

student.popitem()  # Removing the last key-value pair from the dictionary
print(student)  # Printing the dictionary after removing the last key-value pair

del student["is_student"]  # Removing the key-value pair with the key "is_student"
print(student)  # Printing the dictionary after removing the key-value pair

student.keys()  # Getting all the keys in the dictionary
print(student.keys())  # Printing all the keys in the dictionary

student.values()  # Getting all the values in the dictionary
print(student.values())  # Printing all the values in the dictionary

student.items()  # Getting all the key-value pairs in the dictionary
print(student.items())  # Printing all the key-value pairs in the dictionary

student.clear()  # Removing all key-value pairs from the dictionary
print(student)  # Printing the dictionary after removing all key-value pairs