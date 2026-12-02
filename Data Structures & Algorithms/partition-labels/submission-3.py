class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # brute force - each letter can have a min and max ind
        # 2 pass? first pass - for each letter, keep track of start and end. on second pass, construct the lengths of the substrings

        ranges = {}
        for i, char in enumerate(s):
            if char not in ranges:
                ranges[char] = [i, i]
            else:
                ranges[char][1] = i

        res = []
        i = 0
        while i < len(s):
            start, end = ranges[s[i]]
            while i <= end:
                end = max(end, ranges[s[i]][1])
                i += 1
            res.append(end-start+1)
        
        return res