class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # naive: nested loop
        nums = set(nums)
        longest = 0
        for num in nums:
            curr = 0
            if num - 1 not in nums:
                start = num
                while start in nums:
                    start += 1
                    curr += 1
            longest = max(longest, curr)
        return longest