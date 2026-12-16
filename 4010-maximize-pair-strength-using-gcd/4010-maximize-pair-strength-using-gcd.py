class Solution:
    def maxPairStrength(self, nums: list[int]) -> int:
        max=0
        for i in nums:
            for j in nums:
                c=(i*j)//((math.gcd(i,j))**2)
                if(c>=max):
                
                    max=c
                
        return max
        