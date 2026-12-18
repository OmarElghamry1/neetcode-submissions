class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        index_dict = {} # store index of numbers

        for ind, num in enumerate(nums): 
            diff = target - num
            if diff in index_dict: 
                return [index_dict[diff], ind]
            index_dict[num] =  ind
        return []

        