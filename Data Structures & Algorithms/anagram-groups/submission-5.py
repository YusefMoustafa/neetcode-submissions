from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # since there can only be lowercase english letters, we can create 26 buckets, each representing a letter that will store the count of letters of a string.
        # then we will add the string to the hashmap as a value in a list to the key which will be the freq of characters as a tuple.

        # then we return the list of values in the hashmap

        counts = defaultdict(list)

        for word in strs:
            freq_arr = [0] * 26
            for char in word:
                freq_arr[ord(char) - ord('a')] += 1
            key = tuple(freq_arr) # using a tuple will allow us to use the freq_arr as a key to map to words with this freq of chars.
            counts[key].append(word)
        return list(counts.values())

# time complexity: o(n*m)  
# space complexity: O(n)