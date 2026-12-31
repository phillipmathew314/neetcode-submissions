class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adjList = defaultdict(list)
        for source, target, time in times:
            adjList[source].append((time, target))

        seen = set([k])
        time = 0
        heap = adjList[k]
        heapq.heapify(heap)

        while heap:
            endTime, target = heapq.heappop(heap)
            if target not in seen:
                seen.add(target)
                if len(seen) == n:
                    return endTime
                for tm, targ in adjList[target]:
                    heapq.heappush(heap, (endTime + tm, targ))

        return -1