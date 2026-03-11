def find_second_smallest_largest(arr):
    if len(set(arr)) < 2:
        return -1, -1
    unique_arr = sorted(set(arr))
    second_smallest = unique_arr[1]
    second_largest = unique_arr[-2]
    return second_smallest, second_largest

arr = [5, 2, 8, 1, 9, 2, 8]
second_smallest, second_largest = find_second_smallest_largest(arr)
print("Second Smallest:", second_smallest)
print("Second Largest:", second_largest)
