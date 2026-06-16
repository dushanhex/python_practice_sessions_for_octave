"""Given a sorted list of integers and a target value, return the index of the target. If not found, return -1"""

nums = [1, 3, 5, 7, 9, 11, 15]
target = 7

def binary_search(nums, target):
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid           # ✅ return the index
        elif nums[mid] < target:
            left = mid + 1       # ✅ search right half
        else:
            right = mid - 1      # ✅ search left half
    return -1

print(binary_search(nums, target))