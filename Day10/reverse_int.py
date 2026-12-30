# Reverse Integer  #Given a 32-bit signed integer, reverse its digits.
#  Return 0 if the result overflows.

number =int(input("Enter value for number :"))
output =""

if number < 0:
    reverse = int(str(abs(number))[::-1]) * -1
else:
    reverse = int(str(number)[::-1])

if reverse < -2147483648 or reverse > 2147483647:
    print(0)
else:
    print("Reversed Vlaue :",reverse)