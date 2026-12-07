class Solution(object):
    def minSubsequence(self, nums):
        
        nums.sort(reverse = True)

        total = sum(nums)

        ans = 0
        result = []
        for i in range(len(nums)):

            ans += nums[i]
            result.append(nums[i])

            if ans > total - ans:
                break

        return result







        