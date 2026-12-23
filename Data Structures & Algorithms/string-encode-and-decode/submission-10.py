class Solution:

    def encode(self, strs: List[str]) -> str:
        s = ''
        for string in strs:
            s+=str(len(string))
            s+='#'
            s+=string
        return s
    def decode(self, s: str) -> List[str]:
        print(s)
        ans = []
        n = len(s)
        i = 0
        while i < n:
            j = i
            num = ''
            temp  = 0
            while j<n and s[j] !="#":
                num += s[j]
                j+=1
            print(num)
            temp = int(num)
            ans.append(s[j+1:j+temp+1])            
            i = j+temp+1
            
            
        return ans