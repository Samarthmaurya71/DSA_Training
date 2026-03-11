def count_pairs(arr, target):
    freq = {}
    count = 0
    
    for num in arr:
        complement = target - num
        if complement in freq:
            count += freq[complement]
        freq[num] = freq.get(num, 0) + 1
    
    return count

arr1 = [1, 5, 7, -1, 5]
target1 = 6
print(count_pairs(arr1, target1))  

arr2 = [1, 1, 1, 1]
target2 = 2
print(count_pairs(arr2, target2))

arr3 = [10, 12, 10, 15, -1]
target3 = 125
print(count_pairs(arr3, target3))
