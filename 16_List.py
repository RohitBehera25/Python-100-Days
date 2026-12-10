# ! List In Python.

#? 1. What is List in Python?
# * A list is a collection of items in a particular order.

#? 2. What is the difference between List and Array?
# * List can store different types of data, whereas Array can only store the same type of data.

#? 3. How to create a List in Python?
# * List can be created by using square brackets [] or by using the list() constructor.

#? 4. How to access elements in a List?
# * List elements can be accessed by using the index of the element. Index starts from 0.

#? 5. How to add elements in a List?
# * List elements can be added by using the append() method or by using the insert() method.
# * Example:
my_list = [1, 2, 3]
print(my_list[0])  # Output: 1
my_list.append(4) #* It will add the element at the end of the list.
print(my_list)  # Output: [1, 2, 3, 4]
my_list.insert(1, 5) #* It will add the element at the specified index.
print(my_list)  # Output: [1, 5, 2, 3, 4]

#? 6. How to Edit elements in a List?
# * List elements can be edited by using the index of the element.
# * Example:
my_list = [1, 2, 3]
my_list[0] = 10
print(my_list)  # Output: [10, 2, 3]

#? 7. How to delete elements in a List?
# * List elements can be deleted by using the del statement or by using the remove() method
# * Example:
my_list = [1, 2, 3]
del my_list[0] #* It will delete the element at the specified index.
print(my_list)  # Output: [2, 3]

#? 8. Function in List:
# * List has many built-in functions that can be used to perform various operations on the list
# * Example:
my_list = [1, 2, 3, 4, 5]
print(len(my_list))  # Output: 5
print(max(my_list))  # Output: 5
print(min(my_list))  # Output: 1
print(sum(my_list))  # Output: 15
print(sorted(my_list))  # Output: [1, 2, 3, 4, 5]
print(sorted(my_list, reverse=True))  # Output: [5, 4, 3, 2, 1]
print(my_list.count(2))  # Output: 1


# Capitalize the first letter of each word in a string and join them back to form a sentence.
sample = "how are you?"
L = []

for i in sample.split():
    L.append(i.capitalize())

print(L) # ['How', 'Are', 'You?']
print(" ".join(L)) # How Are You?

# Extracting username from email
sample2 = "abc@gmail.com"

print(sample2[:sample2.index("@")]) # abc

# Removing duplicates from a list
L1 = [1,2,3,4,1,3,4]
L = []

for i in L1:
    if i not in L:
        L.append(i)
        
print(L) # [1, 2, 3, 4]