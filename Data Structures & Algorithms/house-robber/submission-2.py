class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        greed = []

        greed.append(nums[0])
        greed.append(max(nums[0], nums[1]))
        
        for i in range(2, len(nums)):
            greed.append(max(nums[i] + greed[i-2], greed[i-1]))
        

        return greed[len(nums) -1]