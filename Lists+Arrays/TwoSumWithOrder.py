# Return all index pairs (i, j) with i < j whose values sum to target, sorted by i then j.

nums = [2, 3, 2, 4, 1, 4]
target = 5

res = []

for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            res.append((i, j))

print(res)