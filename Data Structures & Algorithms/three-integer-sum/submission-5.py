class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        arr = set()
        
        for i in range(len(nums)):
            l, r = i+1, len(nums)-1
            while l < r:
                if -nums[i] == nums[l] + nums[r]:
            
                    arr.add((nums[i], nums[l], nums[r]))
                    r -= 1
                elif -nums[i] < nums[l] + nums[r]:
                    r -= 1
                    continue
                else: 
                    l += 1
                    continue
        for i in arr:
            arr
        return [list(t) for t in arr]