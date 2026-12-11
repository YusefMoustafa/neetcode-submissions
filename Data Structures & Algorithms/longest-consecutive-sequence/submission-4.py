class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # given nums arr where we want to return the longest consecutive sequence of elements that can be formed
        # this means a sequence of elements where each element is 1 greater than the prev. 
        # must be o(n)

        # make a copy of the arr as a set to avoid duplicates and allow for quick lookups
        # notice that we may have multiple sequences, so we should find the start of each sequence by checking if num-1 exists. if not then that is the start
        # iterate over copy, check if start of seq.
        # set sequence = 1
        # while sequence + num is in the copy, then we will keep incrementing our sequence. 
        # once we exit the while loop we compare the sequence with the longest sequence yet and store it in a max var. 
        # once the for loop finishes return max

        copy = set(nums)
        longest_seq = 0
        for num in copy:
            if (num-1) not in copy:
                seq = 1
                while (num + seq) in copy:
                    seq += 1
                longest_seq = max(seq, longest_seq)
        return longest_seq