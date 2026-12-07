# ! Operations on Stings.
#  Arithmetic Operations.
#  Relational Operations.
#  Logical Operations.
#  Loops On Strings.
#  Membership Operations

#? 1.  In Arithmetic Operations only Addition And Multiplication is Possible.

print("Hello" + "World") # HelloWorld
print("*"*10); #**********

#? 2. Relational Operations
 
print("Hello" == "World") #False
print("Hello" == "Hello") #True

print("Ahamdbad" > "Bombay") #False
print("Ahamdbad" < "Bombay") #True
#* Why? Because it follow Lexicographical Order. 
#* Means it compare the first char of both string and then it will decide which is greater or smaller.

print("Ahamdbad" > "ahmedabad") #False
#* Because small letter is greater than capital letter. So, it will return False.

#? 3. Logical Operations

print("Hello" and "World") # World

# ! Note: In Python, "" empty string is considered as False and any non-empty string is considered as True.

print("Hello" or "World") # Hello
print("" or "World")      # World
print("" and "World")     # ""
print(not "")             # True
print(not "Hello")        # False

#? 4. Loops On Strings

x = "Hello World"
for i in x:
    print(i) # It will print each char of string in new line.

for i in x[0:5]:
    print(i) # It will print first 5 char of string in new line.

#? 5. Membership Operations

b = "Rohit"
print("R" in b)  # True
print("z" in b)  # False
print("R" not in b)  # False
print("z" not in b)  # True