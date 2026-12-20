class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hM = {}
        l,r = 0,0
        res = 0
        maxFreq = 0

        while r < len(s):
            hM[s[r]] = hM.get(s[r], 0) + 1
            maxFreq = max(maxFreq, hM[s[r]])
            while (r - l + 1) - maxFreq > k:
                hM[s[l]] -= 1
                l += 1
            res = max(res, r-l+1)
            r += 1
        return res

