class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # minimum sounds like bfs
        # should we do letter by letter each time? or should we build out adjacency list first in n^2
        if endWord not in wordList:
            return 0

        def offByOne(first, second):
            mismatchCount = 0
            for i in range(len(first)):
                mismatchCount += (1 if first[i] != second[i] else 0)
                if mismatchCount > 1:
                    return False
            return mismatchCount == 1

        adjList = defaultdict(list)
        for i in range(len(wordList)):
            if offByOne(beginWord, wordList[i]):
                adjList[wordList[i]].append(beginWord)
                adjList[beginWord].append(wordList[i])
            for j in range(i+1, len(wordList)):
                if offByOne(wordList[i], wordList[j]):
                    adjList[wordList[i]].append(wordList[j])
                    adjList[wordList[j]].append(wordList[i])
        
        count = 1
        queue = [beginWord]
        seen = set()
        while queue:
            for i in range(len(queue)):
                curWord = queue[i]
                if curWord == endWord:
                    return count
                seen.add(curWord)
                newLevel = []
                for w in adjList[curWord]:
                    if w not in seen:
                        newLevel.append(w)
            queue = newLevel
            count += 1

        return 0
