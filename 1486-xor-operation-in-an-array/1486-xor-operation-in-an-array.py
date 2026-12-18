class Solution(object):
    def xorOperation(self, n, start):
        result = []

        for i in range(n):

            result.append(start + 2 * i)

        ans = 0

        for j in range(len(result)):

            ans ^= result[j]

                 

        return ans





        
        