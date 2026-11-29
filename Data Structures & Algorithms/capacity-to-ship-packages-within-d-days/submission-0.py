import math
class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        
        lo,hi=max(weights),sum(weights)
        res=hi
        

        while lo<=hi:

            cap=(hi+lo)//2

            w=0
            dn=1

            for wei in weights:

                if  w+wei> cap:
                    dn+=1
                    w=0
                w+=wei

            if dn<=days:

                    res=cap
                    hi= cap-1
            else:
                    lo=cap+1
        return res

            