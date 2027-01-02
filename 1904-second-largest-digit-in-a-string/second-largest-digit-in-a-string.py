class Solution:
    def secondHighest(self, s: str) -> int:
        sec, fir=-1,-1
        for i in s:
            print(f"{i}:",end=" ")
            if ord(i)>=48 and ord(i)<=57:
                if int(i)>fir:
                    sec=fir
                    fir=int(i)
                elif fir > int(i) > sec:
                    sec = int(i)
                    
            print(f"fir is {sec} and sec is {sec}")                    
        return sec
        