# day 5

# list is a collection of items in a particular order. It is mutable, meaning you can change its content without changing its identity. 

names = ["shriyanshi", "shreya", "sneha", "priya", "ananya"]
print(names)  # Printing the list

elements = [1, 2, 3, 4, 5 , False, True, "shriyanshi", 3.14]
print(elements[0])  # Accessing the first element
print(elements[1])  # Accessing the second element
print(elements[2])  # Accessing the third element
print(elements[3])  # Accessing the fourth element
print(elements[4])  # Accessing the fifth element   
print(elements[5])  # Accessing the sixth element
print(elements[6])  # Accessing the seventh element
print(elements[7])  # Accessing the eighth element
print(elements[8])  # Accessing the ninth element

print(elements[0:5])  # Slicing from index 0 to 4

# list in python is mutable, meaning you can change its content without changing its identity.

elements[0] = 10  # Changing the first element
print(elements)  # Printing the modified list

items = ["apples", "oranges", "bananas", "grapes"]
print(len(items))  # Length of the list

# items.append("mangoes")  # Adding an item to the end of the list
items.insert(1, "kiwi")  # Adding an item at a specific index
print(items)  # Printing the modified list

items.extend(["pears", "pineapples"])  # Adding multiple items to the end of the list
# expend is used to add multiple items to the end of the list. 
# append is used to add a single item to the end of the list.

print(items)  # Printing the modified list

items.remove("kiwi")  # Removing an item from the list only the first occurrence of the item will be removed
print(items)  # Printing the modified list

items.pop(2)  # Removing an item at a specific index without index, it will remove the last item from the list
print(items)  # Printing the modified list
print(items.index("grapes"))  # Finding the index of an item in the list


numbers = [5, 2, 9, 1, 5, 6]
# numbers.sort()  # Sorting the list in ascending order
numbers.sort(reverse=True)  # Sorting the list in descending order

print(numbers)  # Printing the sorted list

print(11 in numbers)  # Checking if an item is in the list