class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # res = []
        hM = {}

        for curr_s in strs:
            freq = [0] * 26
            for c in curr_s:
                freq[ord(c)-ord('a')] += 1
            count = str(freq)
            if count in hM:
                hM[count].append(curr_s)
            else:
                hM[count] = []
                hM[count].append(curr_s)
        
        return list(hM.values())