class Solution(object):
    def trimMean(self, arr):
        arr.sort()

        n = len(arr)
        k = n // 20

        remaining = arr[k:n-k]

        return sum(remaining) / float(len(remaining))
        