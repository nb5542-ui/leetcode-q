
class Solution(object):
    def frequencySort(self, nums):
        freq = {}

        # Step 1: Count frequency of each number
        for i in range(len(nums)):
            freq[nums[i]] = freq.get(nums[i], 0) + 1

        # Step 2: Sort based on frequency and value
        nums.sort(key=lambda x: (freq[x], -x))

        return nums






        
        