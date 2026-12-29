class Solution:
    def decodeString(self, s: str) -> str:
        def decompress():  
            nonlocal cur          
            
            # parse int
            int_start = cur
            while s[cur] != '[':
                cur += 1
            repeats = int(s[int_start:cur])
            
            # parse str
            cur += 1
            string = []
            while s[cur] != ']':
                part = s[cur]
                if part.isdigit():
                    part = decompress() 
                string.append(part)
                cur += 1
            
            return repeats * ''.join(string)

        res = []
        cur = 0
        while cur < len(s):
            part = s[cur]
            if s[cur].isdigit():
                part = decompress()
            res.append(part)
            cur += 1
        return ''.join(res)
            
            