# Remove Given Character from String

#Read a string on the first line and a single character on the second line, 
# then remove every occurrence of that character from the string and 
# print the result. If the character does not appear, print the string unchanged.
word = input()
char = input()

result = word.replace(char, "")

print(result)