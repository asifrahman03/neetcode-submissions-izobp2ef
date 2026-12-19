class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hM = defaultdict(list)
        
        for word in strs:
            freq = [0] * 26
            for c in word:
                freq[ord(c)-ord('a')] += 1
            hMkey = tuple(freq)
            hM[hMkey].append(word)
        
        return list(hM.values())