class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numInd={}
        for i in range(len(nums)):
            comp = target-nums[i]
            if comp in numInd:
                return [numInd[comp],i]
            numInd[nums[i]]=i
        return[]