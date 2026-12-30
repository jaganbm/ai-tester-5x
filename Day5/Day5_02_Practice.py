# Read a sentence and print its longest word. If several words tie, print the first one.

word_txt=str(input("Enter a senctence :"))
print(word_txt)
words=word_txt.split()
print(words)
longest=print(max(words,key=len))