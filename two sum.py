""" Given a list of integers and a target value, return the indices of the two numbers that add up to the target. Assume exactly one solution exists."""

nums = [2,7,11,15]
target = 9

def two_sum(nums, target):
    seen = {}
    for i, num in enumerate (nums) :
        complement = target - num
        if complement in seen:
            return [seen[complement],i]
        seen[num]=i

result = two_sum(nums, target)
print(result)