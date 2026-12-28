class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        #empty dictionary
        count = {}
        result=[]
        for n in nums:
            if n in count:
                count[n]=count[n]+1
            else:
                count[n]=1
        for i in range(k):
            high_count = max(count, key=count.get)
            result.append(high_count)
            del count[high_count]
        return result