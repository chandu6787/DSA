class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        i=0
        j=0
        ans=0
        mp={}
        while j<n:
            mp[s[j]]=mp.get(s[j],0)+1
            if len(mp)==(j-i+1):
                ans=max(ans,j-i+1)
            elif len(mp)<(j-i+1):
                while len(mp)<(j-i+1) and i<=j:
                    mp[s[i]]-=1
                    if mp[s[i]]==0:
                        del mp[s[i]]
                    i+=1
                
            j+=1
        return ans
            
        