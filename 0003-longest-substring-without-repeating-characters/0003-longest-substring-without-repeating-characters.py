class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        n=len(s)
        mp={}
        i,j=0,0
        max_len=0
        while j<n:
            mp[s[j]]=mp.get(s[j],0)+1
            if len(mp)==(j-i+1):
                max_len=max(max_len,j-i+1)
                j+=1
            elif len(mp)<(j-i+1):
                while len(mp)<(j-i+1) and i<=j:
                    mp[s[i]]-=1
                    if mp[s[i]]==0:
                        del mp[s[i]]
                    i+=1
                if len(mp)==(j-i+1):
                    max_len=max(max_len,j-i+1)
                j+=1
        return max_len

        