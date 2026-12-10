from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        

        # given arr of strings
        # we want to group all anagrams together into sublists
        # return the output of sublists in any order 

        # we can iterate over each word in strs and sort each word
        # then lookup that sorted word in the dictionary then append the original word to it. 
        # return all values from dict.
        
        groups = defaultdict(list)
        for word in strs:
            key = ''.join(sorted(word))
            groups[key].append(word)

        return list(groups.values())
