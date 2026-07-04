#brute force
nums=[2,7,11,15]
target = 9

def twoSum(nums, target):
    for i in range(len(nums)):
        for j in range(len(nums)):
            if (i == j):
                continue
            elif (nums[i] + nums[j] == target):
                return([i,j])
   
print(twoSum(nums, target))

# The above code is a brute force solution to the Two Sum problem. It iterates through each pair of indices in the list `nums` and checks if the sum of the elements at those indices equals the `target`. If a valid pair is found, it returns their indices as a list.

#TC = O(n^2) where n is the length of the input list `nums`, since we have a nested loop iterating through the list.
#SC = O(1) since we are not using any additional data structures that grow with the input size.