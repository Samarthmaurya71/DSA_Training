import heapq

def find_kth_largest(nums, k):
    return heapq.nlargest(k, nums)[-1]

nums1 = [3,2,1,5,6,4]
k1 = 2
print(find_kth_largest(nums1, k1))  

nums2 = [3,2,3,1,2,4,5,5,6]
k2 = 4
print(find_kth_largest(nums2, k2))  
