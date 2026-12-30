# Write a program to check if a given number is prime. A prime number is only 
# divisible by 1 and itself.

n = int(input("Enter a number: "))

if n <= 1:
    print("Not a prime number")
else:
    for i in range(2, n):
        if n % i == 0:
            print("Not a prime number")
            break
    else:
        print("Prime Number")