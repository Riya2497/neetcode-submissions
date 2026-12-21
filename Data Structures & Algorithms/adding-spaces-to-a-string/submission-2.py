class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        res = []
        prev = 0
        for i in spaces:
            res.append(s[prev:i])
            prev = i
        res.append(s[prev:])
        return " ".join(res)