class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if hand and len(hand) % groupSize != 0:
            return False
        if groupSize == 1:
            return True
        counter = Counter(hand)
        
        hand.sort()
        i = 0
        
        def makeGroup(start):
            for i in range(groupSize):
                if counter[start] <= 0:
                    return False
                counter[start] -= 1
                start += 1
            return True
        
        while i < len(hand):
            curStart = hand[i]
            if not makeGroup(curStart):
                return False
            while i < len(hand) and counter[hand[i]] == 0:
                i += 1
        
        return True