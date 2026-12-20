class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs or len(strs) == 0:
            return 0

        first_strs = strs[0]

        for i in range(len(first_strs)):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or strs[j][i] != first_strs[i]:
                    return first_strs[:i]
        
        return first_strs