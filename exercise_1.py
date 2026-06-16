nums = [3, 1, 4, 1, 5, 9, 2, 6]

largest = float('-inf')
second_largest = float('-inf')

for num in nums:
    if num == largest:
        continue            # skip duplicates
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest:
        second_largest = num

# after loop ends ↓
if second_largest == float('-inf'):
    print("No second largest exists")
else:
    print("Second largest:", second_largest)