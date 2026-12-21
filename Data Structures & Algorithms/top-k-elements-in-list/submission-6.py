class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # bucket sort

        buckets = [[] for i in range(len(nums) + 1)]
        from collections import Counter
        counts = Counter(nums)
        for num, freq in counts.items():
            buckets[freq].append(num)
        res = []
        for bucket in reversed(buckets): 
            if bucket:
                res.extend(bucket)
        return res[:k]