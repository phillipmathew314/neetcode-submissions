class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # brute force - go through every triplet pair and calculate - O(n^2)
        # the greedy aspect, is that you prefer lesser numbers so they can be consumed by greater ones. so you can filter any triplet that has a number higher than the 3 targets
        
        # only 2 possible cases - there's a triplet that matches target entirely and another triplet with all lesser numbers. OR one triplet has 2 numbers matching and other triplet has 1 number matching

        # filter - then sort - then do 2 pointer

        filtered = [[a, b, c] for a, b, c in triplets if a <= target[0] and b <= target[1] and c <= target[2]]
        if not filtered:
            return False
        
        match = filtered[0]
        for i in range(1, len(filtered)):
            match = [max(match[0], filtered[i][0]), max(match[1], filtered[i][1]), max(match[2], filtered[i][2])]
            if match == target:
                return True
        
        return match == target