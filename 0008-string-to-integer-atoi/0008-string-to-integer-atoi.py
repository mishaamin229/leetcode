class Solution:
    def myAtoi(self, s: str) -> int:
        result=0
        i=0
        n=len(s)
        sign=1
        while i<n and s[i]==' ':
            i+=1
        if i<n and s[i]=='-':
            sign=-1
            i+=1
        elif i<n and s[i]=='+':
            sign=+1
            i+=1
        while i<n and s[i].isdigit():
            digit=int(s[i])
            result=result*10+digit
            i+=1
        result=result*sign
        MIN_INT=-2**31
        MAX_INT=2**31-1
        result=max(MIN_INT,min(MAX_INT,result))
        return result