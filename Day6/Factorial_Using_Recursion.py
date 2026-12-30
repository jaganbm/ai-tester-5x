# Read a number n and print n! (factorial) computed with a recursive method.

n = int(input("Enter a number :"))
fact = 1

for i in range(1, n + 1):
    fact = fact * i

print("Print Factorial :",fact)

