class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hmap = {}
        for s in strs:
            key = frozenset(Counter(s).items())
            if key in hmap:
                hmap[key].append(s) 
            else:
                hmap[key] = [s]
        ans = []
        for k,v in hmap.items():
            ans.append(v)
        return ans
            