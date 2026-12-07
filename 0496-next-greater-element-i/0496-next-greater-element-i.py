class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n=len(nums1)
        ans=[-1]*(n)
        n2=len(nums2)
        for i in range(n):
            idx=nums2.index(nums1[i])
            for j in range(idx,n2):
                if nums2[j]>nums1[i]:
                    ans[i]=nums2[j]
                    break
        return ans

        