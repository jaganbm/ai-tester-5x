# Rotate Array Left by K

array_list = list(map(int, input("Enter array: ").split()))

k = int(input("Enter k: "))

n = len(array_list)

k = k % n

rotated_array = array_list[k:] + array_list[:k]

print("Rotated Array:", rotated_array)