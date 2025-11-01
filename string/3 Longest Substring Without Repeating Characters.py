class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        maxLen = 0
        n = len(s)
        for i in range(n):
            seen = set()
            for j in range(i,n):
                if s[j] in seen:
                    break
                seen.add(s[j])
                maxLen = max(maxLen, j - i + 1)

        return maxLen