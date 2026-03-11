def max_product(nums):
    max_prod = nums[0]
    min_prod = nums[0]
    result = nums[0]

    for i in range(1, len(nums)):
        current = nums[i]
        temp_max = max(current, max_prod * current, min_prod * current)
        temp_min = min(current, max_prod * current, min_prod * current)
        max_prod, min_prod = temp_max, temp_min
        result = max(result, max_prod)

    return result

nums1 = [2,3,-2,4]
print(max_product(nums1))  


nums2 = [-2,0,-1]
print(max_product(nums2))  
