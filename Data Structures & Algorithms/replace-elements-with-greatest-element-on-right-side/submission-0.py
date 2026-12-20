class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        maxi = -1
        n = len(arr)
        for i in range(n-1, -1, -1):
            temp = max(arr[i], maxi)
            arr[i] = maxi
            maxi = temp
        return arr
        