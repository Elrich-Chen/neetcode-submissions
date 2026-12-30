class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        word_1 = [ 0 for i in range(27) ]
        word_2 = [ 0 for i in range(27) ]

        for letter in s:
            word_1[ord(letter.lower()) - ord('a')] += 1
        
        for letter in t:
            word_2[ord(letter.lower()) - ord('a')] += 1
        
        for i in range(27):
            if word_1[i] != word_2[i]:
                return False
        
        return True