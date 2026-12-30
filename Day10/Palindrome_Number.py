# Palindrome Number
# Determine whether an integer is a palindrome without converting it to a string.

number = int(input("Enter a number :"))

original_num= number
reverse_num =0

if number < 0 :
    print ("False")
else:
    while number > 0:
        remainder =number % 10
        reverse_num =reverse_num * 10 + remainder
        number = number // 10

    if original_num == reverse_num:
        print("True")
    else:
        print("False")
