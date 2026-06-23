class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        c=0
        n=None
        for i in nums:
            if c==0:
                n=i
            if i==n:
                c+=1
            else:
                c-=1
        return n