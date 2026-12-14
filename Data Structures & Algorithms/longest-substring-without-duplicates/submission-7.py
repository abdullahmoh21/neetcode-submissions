class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        substr = deque()
        chars = {}      # map of char -> idx
        max_substr = 0
        for c in s:
            while c in chars:
                tmp = substr.popleft()
                del chars[tmp]

            substr.append(c)
            chars[c] = True
            max_substr = max(max_substr, len(substr))
        
        return max_substr
            
                