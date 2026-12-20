class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list)
        for word in strs:
            temp = ''.join(sorted(word))
            mp[temp].append(word)
        return list(mp.values())
        
       
        