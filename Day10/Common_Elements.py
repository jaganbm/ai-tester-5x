# Common Elements of Two Arrays

array1=[12,34,23,45,56]
array2=[23,45,22.47,78]

array1.sort()
array2.sort()

common_array= []

for i in array1:
    if i in array2:
        common_array.append(i)
print ("Common Array from Both :",common_array)

common = list(filter(lambda i:i in array2,array1))

print ("Common Array from Both :",common)