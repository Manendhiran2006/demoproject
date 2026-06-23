class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        r=[]
        t=0
        for i in nums:
            t=t+i
            r.append(t)
        return r