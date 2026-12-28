class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        nums.sort()

        left = 0
        right = len(nums) - 1

        minimum = float('inf')

        while left < right:
            avg = (nums[left] + nums[right]) / 2

            minimum = min(minimum, avg)

            left += 1
            right -= 1

        return minimum