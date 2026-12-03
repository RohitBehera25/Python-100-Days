# *
# * *
# * * *
# * * * *
# * * * * *

rows = int(input("Enter The Number Of Rows : "))

for i in range(1, rows + 1): # This is for rows you want
    for j in range(0,i):     # This is for columns.
        print("*", end= " ")
    print("")

