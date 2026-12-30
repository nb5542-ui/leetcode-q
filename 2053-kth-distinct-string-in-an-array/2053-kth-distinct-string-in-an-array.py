class Solution(object):
    def kthDistinct(self, arr, k):

        freq = {}

       
        for ch in arr:
            freq[ch] = freq.get(ch, 0) + 1

        count = 0

        
        for ch in arr:

            if freq[ch] == 1:
                count += 1

               
                if count == k:
                    
                    return ch

        return ""
            
        