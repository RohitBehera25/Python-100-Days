# ! In Python string is a sequence of Unicode Charcters

# ? Creating a string

a = 'hello'
b = "World"

print(a,b)

# c = 'It's raining outside' ==> In this senior if u used ' ' qoutes then python get confused.
# c = "It's raining outside" ==> That's we used double qoutes.

#* When we want to write a multi-line string at that moment we used """ """ triples quotes

a = """Hi There,
How it is going on 
Is everything is going good?
What about gym? Is it Great"""
print(a)

# ? Indexing in String

e = "Hello World"

print(e[8]) # r

#* Type of Indexing
#   ==> Positive Indexing
#   ==> Negative Indexing

print(e[-1])
print(e[-3])

# ? Slicing

g = "rohitbehera"
#    012345678910
print(g[0:5]) # rohit
print(g[3:])  # itbehera
print(g[:5])  # rohit
print(g[:])   # rohitbehera
print(g[1:7:2]) # oib
# print(g[1:6:-1]) # If first 2 are +ve then 3rd one should be +ve
print(g[-5:-1:2]) # ee
print(g[::-1]) # arehebtihor


# ! Editing and Deleting a String

# ? Strings are Immutable Data Type.. But resign is possible 
# ? del is used for delete for string. But u can't delete the particular chara





