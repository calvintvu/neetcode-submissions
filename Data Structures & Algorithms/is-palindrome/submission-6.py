class Solution:
    def isPalindrome(self, s: str) -> bool:
        # naive: sort strings
        clean_text = "".join(char for char in s if char.isalnum()).lower()
        l, r = 0, len(clean_text) - 1
        while l < r:
            if clean_text[l] != clean_text[r]:
                return False
            l += 1
            r -= 1
        return True