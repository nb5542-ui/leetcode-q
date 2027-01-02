class Solution(object):
    def secondHighest(self, s):

        result = []

        for ch in s:

            if ch.isdigit():
                result.append(ch)

        result = sorted(set(result))

        if len(result) >= 2:
            return int(result[-2])

        return -1
                




        