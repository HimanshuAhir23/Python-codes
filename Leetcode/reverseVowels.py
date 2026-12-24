class Solution:
    def reverseVowels(self, s: str) -> str:
        i =0
        j=len(s)-1
        sl=list(s)
        vowel=('a','e','i','o','u','A','E','I','O','U')
        while i < j:
            if sl[i]  in vowel  and sl[j] in vowel :
                
                sl[i],sl[j]=sl[j],sl[i]
                j-=1
                i+=1 
                
            elif sl[i] in vowel:
                j-=1
            else :
                i+=1
        return "".join(sl)
            
            



        
