class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        result = 0

        for num in num_set:
            if (num - 1) not in num_set:
                next_num = num
                while next_num in num_set:
                    next_num += 1
                result = max(result, next_num - num)
        return result
        