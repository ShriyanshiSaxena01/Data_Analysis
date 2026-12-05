# tuple means immutable list, we cannot change the values of tuple once it is created.

numbers = (1, 2, 3, 4, 5)
print(numbers)  # Printing the tuple    
print(numbers[0])  # Accessing the first element
print(numbers[1])  # Accessing the second element
print(numbers[2])  # Accessing the third element
print(numbers[3])  # Accessing the fourth element
print(numbers[4])  # Accessing the fifth element
print(len(numbers))  # Getting the length of the tuple

single_element_tuple = (1,)  # Creating a single element tuple, we need to add a comma after the element
print(single_element_tuple)  # Printing the single element tuple

items = ("apples", "oranges", "bananas", "grapes")
print(len(items))  # Getting the length of the tuple
print(items[-1])  # Printing the last element of the tuple
print(items[0])  # Printing the first element of the tuple

print(items.index("grapes"))  # Finding the index of an item in the tuple

list_from_tuple = list(items)  # Converting tuple to list
print(list_from_tuple)  # Printing the converted list
list_from_tuple.append("kiwi")  # Adding an item to the list
print(list_from_tuple)  # Printing the modified list