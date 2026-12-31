class Solution:
    def sortSentence(self, s: str) -> str:
        words=s.split()
        res=[""]*len(words)
        for i in words:
            position=int(i[-1])
            actual_word=i[:-1]
            res[position-1]=actual_word
        return " ".join(res)
