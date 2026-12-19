from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams_dict = defaultdict(list)

        # build the key
        for str in strs:
            count = [0] * 26
            for ch in str:
                count[ord(ch) - ord('a')] += 1

            # convert it into immutable object cause count is dict and dict can't be key
            key = tuple(count)
            anagrams_dict[key].append(str)
        
        return list(anagrams_dict.values())