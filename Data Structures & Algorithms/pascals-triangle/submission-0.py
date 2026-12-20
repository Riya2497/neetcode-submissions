class Solution:
    def generate(self, n: int) -> List[List[int]]:
        ans = []

        temp = [1]
        ans .append(temp)

        for i in range(1, n):
            temp = [1]
            for j in range(1, i):
                temp.append(ans[i-1][j-1]+ans[i-1][j])
            temp.append(1)
            ans.append(temp)
        return ans

       

        