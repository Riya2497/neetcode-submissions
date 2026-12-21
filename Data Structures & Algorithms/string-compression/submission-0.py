class Solution:
    def compress(self, chars: List[str]) -> int:
        ans = ""
        n = len(chars)
        i = 0

        while i < n:
            
            j = i+1
            while j < n and chars[j] == chars[i]:
                j += 1
            count = j-i
            ans += chars[i]
            if count > 1:
                ans += str(count)
            i = j
        for i in range(0,len(ans)):
            chars[i] = ans[i]
        return len(ans)

        