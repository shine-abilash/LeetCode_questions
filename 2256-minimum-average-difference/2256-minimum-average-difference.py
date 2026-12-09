class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        mini = float('inf')
        ans = 0
        n = len(nums)

        for i in range(n):
            left += nums[i]

            left_avg = left // (i + 1)

            right_sum = total - left

            if i == n - 1:
                right_avg = 0
            else:
                right_avg = right_sum // (n - i - 1)

            diff = abs(left_avg - right_avg)

            if diff < mini:
                mini = diff
                ans = i

        return ans