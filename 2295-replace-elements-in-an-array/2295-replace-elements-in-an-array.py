class Solution(object):
    def arrayChange(self, nums, operations):

        freq = {}
        for i in range(len(nums)):
            freq[nums[i]] = i

        for x,y in operations:

            idx = freq[x]

            nums[idx] = y

            del freq[x]
            freq[y] = idx

        return nums

        


            





