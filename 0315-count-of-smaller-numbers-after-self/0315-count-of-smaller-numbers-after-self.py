class Solution(object):
    def countSmaller(self, nums):

        n = len(nums)

        counts = [0] * n

        indices = list(range(n))

        def merge_sort(indices):

            if len(indices) <= 1:

                return indices
            mid = len(indices) // 2

            left = merge_sort(indices[:mid])

            right = merge_sort(indices[mid:])

            merged = []
            i = 0
            j = 0
            smaller = 0

            while i < len(left) and j < len(right):

                if nums[left[i]] <= nums[right[j]]:

                    counts[left[i]] += smaller
                    merged.append(left[i])
                    i += 1

                else:
                    smaller += 1
                    merged.append(right[j])
                    j += 1
            while i < len(left):
                counts[left[i]] += smaller
                merged.append(left[i])

                i += 1

            while i < len(left):

                counts[left[i]] += smaller
                merged.append(left[i])
                i += 1

            while j < len(right):
                merged.append(right[j])

                j += 1
            return merged

        merge_sort(indices)

        return counts


        























        

        