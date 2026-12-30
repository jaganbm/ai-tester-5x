# Check if Two Strings Are Rotations

# Read two strings and determine whether the second string is a rotation of the first 
# (for example, cdab is a rotation of abcd). Print true if it is a rotation, 
# otherwise print false. 
# # Two strings of different lengths can never be rotations of each other.

word1=str(input("Enter first word :"))
word2=str(input("Enter second word :"))

if len(word1)==len(word2) and word2 in (word1+word1):
    print("True")
else:
    print("false")
