# Read a sentence and capitalize the first letter of every word
#  while making the remaining letters of each word lowercase. Words are separated by spaces; 
# print the result with single spaces between words.

label=str(input("Enter the sentence :"))

print(label.capitalize())
print(label.title())
print(" ".join(word.capitalize() for word in label.split()))
