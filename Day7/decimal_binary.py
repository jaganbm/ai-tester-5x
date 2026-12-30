# Decimal To Binary
# Read a non-negative integer n and convert it to its binary representation using repeated division by 2. You must NOT use built-in radix helpers such as Integer.toBinaryString, Number.prototype.toString(2), 
# or bin(). Print the binary string with no leading zeros (print "0" for n = 0).

x = int(input("Enter value for n: "))

binary = ""

if x == 0:
    binary = "0"
else:
    while x > 0:
        rem = x % 2
        binary = str(rem) + binary
        x = x // 2

print("Binary value:", binary)