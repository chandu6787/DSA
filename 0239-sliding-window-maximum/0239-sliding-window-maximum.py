class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        i,j=0,0
        n=len(nums)
        q=deque([])
        ans=[]
        while j<n:
            while q and q[-1]<nums[j]:
                q.pop()
            q.append(nums[j])
            if (j-i+1)<k:
                j+=1
            elif (j-i+1)==k:
                ans.append(q[0])
                if q and q[0]==nums[i]:
                    q.popleft()
                i+=1
                j+=1
        return ans


        