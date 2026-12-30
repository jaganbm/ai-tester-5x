# Read a number and check whether it is an Armstrong number (sum of its digits each raised to the power of the digit count 
# equals the number itself). Print 'Armstrong' or 'Not Armstrong'.

n = int(input("Enter a number: "))

temp = n
digits = len(str(n))
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit ** digits
    temp = temp // 10

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")