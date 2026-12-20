class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        ans = []
        n = len(nums)

        for i in range(n):
            temp = target - nums[i]
            if temp in map:
                ans.append(map[temp])
                ans.append(i)
                return ans
            map[nums[i]] = i
        return ans

        