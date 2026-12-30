# Two Sum
#LeetCode Easy
# Given an array of integers and a target sum, 
# return the indices of two numbers that add up to the target.

numbers =[2,5,7,9]
target = 16

for i in range(len(numbers)):
    for j in range(i +1,len(numbers)):
        if numbers [i] + numbers [j] == target:
            print(i,j)