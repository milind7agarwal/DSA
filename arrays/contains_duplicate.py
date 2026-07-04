nums = [1,2,3,1]

#brute force
def containsDuplicate(nums):
    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False

#TC = O(n^2) bcz of nested loops
#SC = O(1) no extra space

#better
def containsDuplicate(nums):
    nums.sort()
    for i in range(len(nums)):
        if nums[i] == nums[i-1]:
            return True
    return False

#TC = O(nlogn)
#SC = O(1) or O(n) depending upon sorting algo

#optimal solution
def containsDuplicate(nums):
    seen = set()
    for i in nums:
        if i in seen:
            return True
        seen.add(i)
    return False   

#TC = O(n)
#SC = O(N)
         
print(containsDuplicate(nums))

