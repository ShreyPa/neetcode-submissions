class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0 
        t = 1

        while i < len(nums):
            while t < len(nums):
                if nums[i] + nums[t] == target and i != t:
                    return [i, t]
                t+=1 
            t = 0
            i+=1
        
        
            