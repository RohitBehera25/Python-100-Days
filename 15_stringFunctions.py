# ! 1. Common Functions

# ? len
# ? max
# ? min
# ? sorted

c = "kolkata"

print(len(c)) # 7
print(max(c)) # t
print(min(c)) # a
print(sorted(c)) # ['a', 'a', 'k', 'k', 'l', 'o', 't'] => It give in the form of list
print(sorted(c, reverse = True)) # ['t', 'o', 'l', 'k', 'k', 'a', 'a']

# ! 2. Capitalize/Title/Upper/Lower/Swapcase

d = "it is running outside"

print(d.capitalize()) # It is running outside. Note!! It Will not change the orginal string
print(d.title())      # It Is Running Outside
print(d.upper())      # IT IS RUNNING OUTSIDE
print(d.lower())      # it is running outside

e = "Hello EverYOne"

print(e.swapcase())   # hELLO eVERyoNE 

# ! 3. count

f = "where is your home"

print(f.count("e"))   # 3

# ! 4. Find/Index

g = "I am going outside"

print(g.find("I"))    # 0. Note!! it will return first matching index
print(g.find("i"))    # 7
print(g.find("x"))    # -1

print(g.index("g"))   # 5
# print(g.index("w"))   # code fata gaya ga. 

# ? The only difference betwe find and index is if it is present then it will give that index value.
# ? If not "find" will give "-1" and "index" will give "error".

# ! 5. endswith/startswith

a = "She is coming in are home"

print(a.endswith("ome"))   # True
print(a.endswith("zxcvb")) # False

print(a.startswith("home")) # False
print(a.startswith("She"))  # True

# ! 6. format

b= "what u have in your {} and It is made of {}??"

print(b.format("chicken briyani", "chicken")) 
# what u have in your chicken briyani and It is made of chicken??

b= "what u have in your {0} and It is made of {1}??"
print(b.format("chicken briyani", "chicken"))
# what u have in your chicken briyani and It is made of chicken??

b= "what u have in your {1} and It is made of {0}??"
print(b.format("chicken briyani", "chicken"))
# what u have in your chicken and It is made of chicken briyani??

b= "what u have in your {name} and It is made of {food}??"
print(b.format(name = "chicken briyani", food="chicken"))
# what u have in your chicken briyani and It is made of chicken??

# ! 7. isalnum / isalpha / isdecimal / isdigit / isidentifer

v= "FLAT200"
print(v.isalnum()) # True. It is checking weather the string contain only alphanumeric(both string and number)

w = "FLAT"
print(w.isalpha()) # True.  It is checking weather the string contain only alphabets

x = "200"          # True
print(x.isdecimal()) 

y = "2000"         # True
print(y.isdigit())

z = "Hello World"  # False
print(z.isidentifier())

z = "Hello_World"  # True
print(z.isidentifier())

# ! 8. split

s = "Who is your mother"

print(s.split())     # ['Who', 'is', 'your', 'mother']. It will convert string into list
print(s.split("is")) # ['Who ', ' your mother']
print(s.split("cvb"))# ['Who is your mother']


# ! 9. Join

f = ['Who', 'is', 'your', 'mother']
print(" ".join(f))  # Who is your mother
print("//".join(f)) # Who//is//your//mother

# ! 10. replace

g = "Hi!! My name is Rohit"
print(g.replace("Rohit","Sumit")) # Hi!! My name is Sumit

# ! 11. Strip 

h = "            Rohit            "
print(h.strip())    # Rohit