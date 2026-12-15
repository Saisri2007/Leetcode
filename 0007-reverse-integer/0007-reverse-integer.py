
class Solution:
    def reverse(self, x: int) -> int:
        c=0
        if x<0:
            x=-1*x
            while x>0:
                r=x%10
                if c > 214748364 or (c == 214748364 and r > 8):
                    return 0
                c=c*10+r
                x=x//10
            return -c

        while x>0:
            r=x%10
            if c > 214748364 or (c == 214748364 and r > 7):
                return 0
            c=c*10+r
            x=x//10

        return c
