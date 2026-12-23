class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        hM = defaultdict(int)

        l,r = 0,0
        maxFreq = 0
        res = 0

        while r < len(s):
            hM[s[r]] += 1
            maxFreq = max(maxFreq, hM[s[r]])

            if (r-l+1) - maxFreq <= k:
                res = max(res, r - l + 1)
            else:
                hM[s[l]] -= 1
                l += 1
            r += 1
        return res