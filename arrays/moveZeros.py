#we need to move zeros to the end of the array while maintaining the relative order of the non-zero elements. We can do this by using two pointers, one for iterating through the array and another for keeping track of the position to place the next non-zero element.
nums = [0,1,0,3,12]
def moveZeroes(nums):
    left = 0
    for right in range(len(nums)):
        if nums[right] != 0:
            nums[right], nums[left] = nums[left], nums[right]
            left += 1
    return nums

print(moveZeroes(nums))

#TC=O(N)
#SC= o(1)