# ! Tuples in Python
#? 1. What is a Tuple in Python?
#*  ==> A tuple is a collection of items that are ordered and immutable (cannot be changed after creation).
#? 2. How to create a Tuple in Python?
#*  ==>Tuples can be created by using parentheses () or by using the tuple() constructor.

#* Create a tuple

T1 = ()
print(T1) # ()
print(type(T1)) # <class 'tuple'>

T2 = (1,2,3,4,5)
print(T2) # (1, 2, 3, 4, 5)

T3 = ("Helloo",4,5,6)
print(T3) # ('Helloo', 4, 5, 6)

T4 = (1,2,3,(1,4))
print(T4) # (1, 2, 3, (1, 4))

T5 = (1)
print(T5) # 1 This is not a tuple It is int

T6 = ("String")
print(T6) # This is also not a tuple

T7 = ("One",)
print(T7) # ('One',) If We want to make single tuple then We have to apply space.

T8 = tuple("Goaa")
print(T8) # ('G', 'o', 'a', 'a')

T9 = tuple([1,2,3,4,5])
print(T9) # (1, 2, 3, 4, 5)

#* Access

T10 = (1,2,3,4,5)
print(T10[0]) # 1

#* Edit

# T10[0] = 10 # This will raise an error because tuples are immutable
# ! Note: The Only difference between list and tuple is that list is mutable and tuple is immutable.

# Adding
# We cannot add elements to a tuple after it has been created, but we can concatenate tuples to create a new tuple.

#* Deleting
 
del T10 # This will delete the entire tuple T10


