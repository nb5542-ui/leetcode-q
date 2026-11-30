class Solution(object):
    def countCharacters(self, words, chars):
        freq = {}

        for ch in chars:
            freq[ch] = freq.get(ch,0) + 1

        result = 0

        for word in words:
            word_freq = {}

            for ch in word:
                word_freq[ch] = word_freq.get(ch, 0) + 1

            good = True

            for ch in word_freq:

                if word_freq[ch] > freq.get(ch, 0):
                    good = False
                    break

            if good:
                result += len(word)

        return result
        