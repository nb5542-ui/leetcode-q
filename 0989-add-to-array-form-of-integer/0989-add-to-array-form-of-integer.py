class Solution(object):
    def addToArrayForm(self, num, k):
        
        result = int("".join(map(str, num)))

        ans = result + k

        digits = list(map(int, str(ans)))

        return digits
        