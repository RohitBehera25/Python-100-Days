import random

jackpot = random.randint(1, 100)

# guess = int(input("Guess The Number : "))
# counter = 1

# while guess != jackpot:
#     if guess < jackpot:
#         print("Guess Higher")
#     else: 
#         print("Guess Lower")
#     guess = int(input("Guess The Number : "))
#     counter+=1

# print("You Guess Corrected..!!!")
# print("You Took",counter,"attend")

# ! Range Function 

print(range(4)) #range(0, 4)
print(list(range(1,6))) #[1, 2, 3, 4, 5]
print(list(range(4))) #[0, 1, 2, 3]
print(list(range(1,10,2))) #[1, 3, 5, 7, 9]
print(list(range(10,0,-2))) #[10, 8, 6, 4, 2]

# ! Sequence


# ! For Loop

for i in range(1,10):
    print(i) # It will print from 1 to 10

for i in "Nagpur":
    print(i) # It will Print Like this N a g p u r

for i in [1,2,3,4,5]: #? This is With List
    print(i) # It will print from 1 to 5

for i in (1,2,3,4,5): #? This is With Tuples
    print(i) # It will print from 1 to 5

for i in {1,2,3,4,5}: #? This is With Set
    print(i) # It will print from 1 to 5

