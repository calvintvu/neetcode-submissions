class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import Counter

        if len(s) != len(t):
            return False

        s_count = Counter(s)
        t_count = Counter(t)
        
        for letter in s_count.keys():
            if letter not in t_count:
                return False
            if s_count[letter] != t_count[letter]:
                return False
        return True
