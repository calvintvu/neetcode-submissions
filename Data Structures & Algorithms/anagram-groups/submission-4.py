class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        from collections import defaultdict
        
        # approach 1: sort each string and place into buckets:
        # approach 2: frequency array that we can hash
        
        grouped = defaultdict(list)
        for s in strs:
            freq_arr = [0 for i in range(26)]
            for c in s:
                char_to_index = ord(c) - 96
                freq_arr[char_to_index - 1] += 1
            hash_list = hash(tuple(freq_arr))
            grouped[hash_list].append(s)
        res = []
        for group in grouped.values():
            res.append(group)
        return res