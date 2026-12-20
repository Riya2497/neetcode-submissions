class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        ans = 0
        curr_sum = 0
        n = len(nums)

        for i in range(n):
            curr_sum += nums[i]
            ans = max(ans, curr_sum)
            if nums[i] == 0:
                curr_sum = 0
        return ans
        