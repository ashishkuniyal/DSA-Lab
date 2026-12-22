class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count={}
        for ch in s:
            count[ch]=count.get(ch,0)+1
        freq=sorted(count.values())
        delete=0
        while len(freq)>k:
            delete+=freq.pop(0)
        return delete