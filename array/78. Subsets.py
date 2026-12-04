class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        r=[]
        def back(current,index):
            if index==len(nums):
                r.append(current)
                return
            back(current+[nums[index]],index+1)
            back(current,index+1)
        back([],0)
        return r
