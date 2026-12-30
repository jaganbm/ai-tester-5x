# Second Largest Number 23 12 54 42 13 13

array_list=list (map(int,input ("Enter lsit:").split()))
print(array_list)
array_list.sort()

if len(array_list) < 2:
    print("Second largest number does not exist")
else:
    second_largest= array_list [-2]
    print("Second Largest Number :",second_largest)
