# ! Sets is python 
# sets are unordered collection of unique elements.

# ? Rules of sets:
# 1. sets do not allow duplicate elements.
# 2. sets have no index, so we cannot access items in sets by referring to an index.
# 3. sets don't allow mutable data types like list, dictionary, or other sets as elements of a set.
# 4. sets itself is a mutable data types.

# ? Creating a set
#* To creating the empty set.
S1 = {}
print(type(S1))  # <class 'dict'>, this is not a set, this is a dictionary.

#* To create an empty set, we need to use the set() constructor.
S2 = set()
print(type(S2))  # <class 'set'>

#* To create a heterogeneous set, we can use curly braces {} and separate the elements with commas.
S3 = {1, True, 3, 4.5, 5}
print(S3)  # {1, True, 3, 4.5, 5}
print(type(S3))  # <class 'set'>

#* ***Rule 1: sets do not allow duplicate elements.***
S4 = {1, 2, 3, 4, 5, 1, 2, 3}
print(S4)  # {1, 2, 3, 4, 5}, duplicate elements are removed.

#* ***Rule 3: sets don't allow mutable data types like list, dictionary, or other sets as elements of a set.***
# S5 = {1, 2, 3, [4, 5]}
# This will raise a TypeError: unhashable type: 'list'

S6 = {1, 2, 3, (4, 5)}
print(S6)  # {1, 2, 3, (4, 5)}, tuple is immutable, so it can be an element of a set.

S7 = {(1,2,3,4),"Hello"}
print(S7) # {(1, 2, 3, 4), 'Hello'}

# S8 = {{123},{124}}
# print(S8) # This will raise a TypeError: unhashable type: 'set', because set is mutable.

# ? Access items in a set

# ==> We cannot access items in a set by referring to an index, because sets are unordered collection of unique elements.

# ? Editing a set

# ==> We can't edit items in a set, but we can add new items to a set using the add() method.

# ? Adding items to a set
# ==> We can add a single item to a set using the add() method.
S9 = {1,2,4,5,6,7}
S9.add(100)
print(S9) # {1, 2, 4, 5, 6, 7, 100}

# ? Deleting items from a set
# ==> It has three ways del, remove and pop methods.
# => The del method is used to delete the entire set.
S11 = {1,2,4}
del S11 
# print(S11) # This will raise a NameError: name 'S11' is not defined, because the set has been deleted.

S12 = {1,2,4,5,6}
S12.remove(1)
print(S12) # {2, 4, 5, 6}, the remove() method removes the specified item from the set.

S13 = {1,2,4,5,6}
S13.pop()
print(S13) # {2, 4, 5, 6}, the pop() method removes a random item from the set.
S13.pop()
print(S13) # {4, 5, 6}, the pop() method removes the first item from the set, because it follow hashing order.


# ? Set Operations  

#* Concatenation of sets is not possible.
S22 = {1,2,3}
S23 = {4,5,6}
# print(S22 + S23) # This will raise a TypeError: unsupported operand type(s) for +: 'set' and 'set'

#* We cannot multiply sets.
S24 = {1,2,3}
# print(S24 * 3) # This will raise a TypeError: unsupported operand type

#* Looping is possible in sets.
S25 = {1,2,3,4,5}
for i in S25:
    print(i)

#* Membership Operators are possible in sets.
S26 = {1,2,3,4,5}
print(1 in S26) # True
print(6 in S26) # False

# ? Function in Sets

S27 = {1,2,3,4,5}
print(len(S27)) # 5
print(max(S27)) # 5
print(min(S27)) # 1
print(sorted(S27)) # [1, 2, 3, 4, 5]
print(sorted(S27, reverse=True)) # [5, 4, 3, 2, 1]

# Set Methods
S33 = {1,2,3,4,5,6,6}
S44 = {2,1,4,5,6,7,8}

print(S33.union(S44)) # {1, 2, 3, 4, 5, 6, 7, 8}, union() method returns a new set with all items from both sets.
print(S33.intersection(S44)) # {1, 2, 4, 5, 6}, intersection() method returns a new set with items that are common to both sets.
print(S33.difference(S44)) # {3}, difference() method returns a new set with items that are in the first set but not in the second set.
print(S44.difference(S33)) # {7, 8}, difference() method returns a new set with items that are in the second set but not in the first set.
print(S33.symmetric_difference(S44)) # {3, 7, 8}, symmetric_difference() method returns a new set with items that are in either set, but not in both sets.
print(S33.isdisjoint(S44)) # False, isdisjoint() method returns True if two sets have no items in common.
print(S33.issubset(S44)) # False, issubset() method returns True if all items in the first set are present in the second set.
print(S33.issuperset(S44)) # False, issuperset() method returns True if all items in the second set are present in the first set.