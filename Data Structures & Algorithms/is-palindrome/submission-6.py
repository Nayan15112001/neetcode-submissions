class Solution:
    def isPalindrome(self, s: str) -> bool:
        new = ''
        for c in s:
            if c.isalnum():
                new+=c.lower()
        print(new)
        return new[::-1] == new