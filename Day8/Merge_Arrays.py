# Merge Two Sorted Arrays

arra_1 = list(map(int, input("Enter array1: ").split()))
arra_2 = list(map(int, input("Enter array2: ").split()))

arra_1.sort()
arra_2.sort()

print(arra_1)
print(arra_2)

merged_array=arra_1 + arra_2
merged_array.sort()
print(sorted(merged_array))
print("Merged Array Sort:", merged_array)
