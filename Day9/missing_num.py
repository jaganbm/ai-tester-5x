# Find the Missing Number

array_list = list(map(int, input("Enter List Values: ").split()))
print("Print List Values:", array_list)
array_list.sort()

n = len(array_list) + 1

for i in range(n - 1):
    if array_list[i] != i + 1:
        missing_num = i + 1
        break
else:
    missing_num = n

print("Missing Number:", missing_num)