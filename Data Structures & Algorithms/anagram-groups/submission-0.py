class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        words = {}
        for w in strs:
            label = "".join(sorted(w))
            if label not in words:
                words[label]=[]
            words[label].append(w)
            
        return list(words.values())
