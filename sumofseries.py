# Program to find the sum of the series 
# 1 - 2 + 3 - 4 + ... + n

n = int(input("Enter the value of n : "))

sum = 0

for i in range(1, n + 1 ):
    if i % 2 == 0: 
        sum = sum - i
    else:
        sum = sum + i

print("SUM = ", sum)