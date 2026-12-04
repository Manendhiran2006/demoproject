class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        r=[]
        for num in nums1:
            index = nums2.index(num)
            ans=-1
            for j in range(index+1,len(nums2)):
                if nums2[j]>num:
                    ans=nums2[j]
                    break
            r.append(ans)
        return r
