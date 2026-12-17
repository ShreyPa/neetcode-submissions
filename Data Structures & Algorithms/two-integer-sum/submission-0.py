class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i = 0 
        t = 1

        while i < len(nums):
            while t < len(nums):
                if nums[t] + nums[i] == target:
                    return [i, t]
                t+=1 
            i+=1
        return []
        
            