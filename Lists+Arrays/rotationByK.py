# Rotate right by k positions; support k larger than length and empty lists.
nums=[1, 2, 3, 4]; k=6

if len(nums) == 0:
    print("the list is empty!")
else:
    res = [0] * len(nums)
    if k > len(nums): k = k % len(nums)
    for i in range(len(nums)):
        if i+k >= len(nums):
            res[(i+k - len(nums))] = nums[i]
        else:
            res[i+k] = nums[i]
print(res)

