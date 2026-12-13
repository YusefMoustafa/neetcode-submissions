class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # given nums arr.
        # return an arr output where output[i] is the product of all elements in nums except nums[i].

        # we can calc the prefix and postfix to help us get the product of elements before the i'th element and after. 
        # so we will build 2 arrays.
            # prefix we will iterate elements of nums from L->R
            # prefix[i] = nums[i-1] * prefix[i-1]

            # postfix we will iterate elements of nums from R->L
            # postfix[i] = nums[i+1] * postfix[i+1]

            # store the product of the arr in res, where res[i] = prefix[i] * postfix[i]

        prefix = [0] * len(nums)
        postfix = [0] * len(nums)

        prefix[0] = postfix[-1] = 1

        res = [0] * len(nums)

        for i in range(1, len(nums)):
            prefix[i] = nums[i-1] * prefix[i-1]
        for i in range(len(nums)-2, -1, -1):
            postfix[i] = nums[i+1] * postfix[i+1]
        
        for num in range(len(nums)):
            res[num] = prefix[num] * postfix[num]

        return res