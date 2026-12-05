# sets means unordered collection of unique elements, we cannot have duplicate values in a set.

set1 = {1, 2, 3, 4, 5 , 5, 6, 7, 8, 9, 10} #the duplicate value 5 will be removed from the set
print(set1)  # Printing the set


#  we dont allow duplicate values in a set, if we try to add a duplicate value to a set, it will be ignored.

# sets methods

set1.add(11)  # Adding an element to the set
print(set1)  # Printing the set after adding an element

set1.update([12, 13, 14])  # Adding multiple elements to the set
print(set1)  # Printing the set after adding multiple elements

items = {"orange", "apple", "banana", "grapes"}
print(items)  # Printing the set
items.add("kiwi")  # Adding an element to the set
print(items)  # Printing the set after adding an element
items.update(["mango", "pear"])  # Adding multiple elements to the set
print(items)  # Printing the set after adding multiple elements

# doesnot promise the order of the elements in the set, it can be different every time we print the set.

items.remove("banana")  # Removing an element from the set
print(items)  # Printing the set after removing an element


items.discard("kiwi")  # Removing an element from the set, if the element is not present in the set, it will not raise an error
print(items)  # Printing the set after removing an element

items.pop()  # Removing a random element from the set, since sets are unordered, we cannot specify which element to remove
a =items.pop()  # Removing a random element from the set, since sets are unordered, we cannot specify which element to remove
print(items)  # Printing the set after removing a random element
print(a)  # Printing the removed element

print(len(items))  # Getting the length of the set


items.clear()  # Removing all elements from the set
print(items)  # Printing the set after removing all elements





# operations on sets

a = {1, 2, 3, 4, 5}
b = {4, 5, 6, 7, 8}


result = a.union(b)  # Union of two sets, it will return a new set with all the unique elements from both sets
print(result)  # Printing the union of two sets


result = a.intersection(b)  # Intersection of two sets, it will return a new set with only the common elements from both sets
print(result)  # Printing the intersection of two sets