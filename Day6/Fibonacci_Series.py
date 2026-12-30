# Read a number n and print the first n terms of the Fibonacci series (starting 0, 1) 
# separated by spaces.

n = int(input("Enter the number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b