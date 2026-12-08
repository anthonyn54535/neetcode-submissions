class Solution:
    def climbStairs(self, n: int) -> int:
        #recursive solution
        # if(n==2)
        # return 2;
        # else:
        # return climbStairs(n-1) + climbStairs(n-2);
        if n <=2:
            return n
        DP = [0] * (n+1)
        DP[1] = 1
        DP[2] = 2
        for i in range(3,n+1):
            DP[i] = DP[i-1] + DP[i-2]

        return DP[n]
        