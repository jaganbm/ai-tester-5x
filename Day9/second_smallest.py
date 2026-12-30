# Second Smallest Number 23 12 54 42 13 13

array_list=list (map(int,input ("Enter lsit:").split()))
array_list =list(set(array_list))
print(array_list)
array_list.sort()

if len(array_list) < 2:
    print("Second smallet number does not exist")
else:
    second_smllest= array_list [1]
    print("Second Smallest Number :",second_smllest)
