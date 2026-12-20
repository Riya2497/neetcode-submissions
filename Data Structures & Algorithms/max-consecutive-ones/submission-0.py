class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        curr_sum = 0
        n = len(nums)

        for i in range(n):
            if nums[i] == 1:
                curr_sum += 1
            else:
                ans = max(ans, curr_sum)
                curr_sum = 0
        ans = max(ans, curr_sum)
        return ans
        