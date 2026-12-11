class Solution:
    def encode(self, strs: List[str]) -> str:
        original_string = ""
        for i in range(len(strs)):
            original_string+=str(len(strs[i]))
            original_string+="#"
            original_string+=strs[i]
        return original_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0
        start = 0
        while i < len(s):
            if s[i] == "#":
                length = int(s[start:i])
                decoded_string.append(s[i+1:i+1+length])
                i = i + 1 + length
                start = i
            else:
                i+=1
        return decoded_string
                






        
        
