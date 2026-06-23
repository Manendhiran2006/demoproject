class Solution:
    def reverseVowels(self, s: str) -> str:
        v=set("aeiouAEIOU")
        a=list(s)
        i,j=0,len(a)-1
        while i<j:
            while i<j and a[i] not in v:
                i+=1
            while i<j and a[j] not in v:
                j-=1
            a[i],a[j]=a[j],a[i]
            i+=1
            j-=1
        return "".join(a)