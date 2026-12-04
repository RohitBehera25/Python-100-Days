# ! What is Module?
# ==> Consider the Module to be same as a code library.
# help('modules')

# ! Example of Python Modules

# ? ---Math Module---
import math

print(math.pi)
print(math.factorial(5))
print(int(math.pow(2,3)))
print(math.sqrt(2))

# ? ---random Module---

import random

print(random.randint(1,4)) # any random no between 1 to 4

a = [1,2,4,5,6]
random.shuffle(a)
print(a)

# ? ---time Module---

import time

print(time.time()) #1796351092.7399626
print(time.ctime()) #Fri Dec  4 07:54:52 2026

print("hello")
time.sleep(2) # After 2 sec it will execute next line of code
print("world")

# ? ---os Module---

import os

print(os.getcwd())
print(os.listdir())