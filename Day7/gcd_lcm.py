# GCD and LCM of Two Numbers

# Read two positive integers and compute their Greatest Common Divisor (GCD)
#  and Least Common Multiple (LCM). Print the GCD on the first line as 
# "GCD: x" and the LCM on the second line as "LCM: y".

import math

x=int(input("Enter value for x :"))
y=int(input("Enter value for y :"))

gcd_result=math.gcd (x,y)
lcm_result=math.lcm(x,y)

print("GCD :",gcd_result)
print("LCM :",lcm_result)