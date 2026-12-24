class Solution:
    def reverseWords(self, s: str) -> str:
        words=s.split()
        l=len(words)
        i=0
        j=l-1
        while i < j:
            words[i],words[j]=words[j],words[i]
            i+=1
            j-=1
        return " ".join(words)
        
