# Binary Search
array_list = list(map(int, input("Enter array: ").split()))
target = int(input("Enter target: "))
low = 0
high = len(array_list) - 1
found = -1

while low <= high:
    mid = (low + high) // 2
    if array_list[mid] == target:
        found = mid
        break
    elif array_list[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
print(found)