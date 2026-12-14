class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums.sort()
        l, r = 0, 1
        i = 0
        if len(nums) == 1:
            return False
        while i < len(nums):
            print(r)
            if nums[l] == nums[r]:
                return True
            elif r == len(nums)-1:
                return False
            else:
                l+=1
                r+=1
        return False