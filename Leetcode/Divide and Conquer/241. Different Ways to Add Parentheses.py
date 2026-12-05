"""
Given a string expression of numbers and operators, return all possible results from computing all the different possible ways to group numbers and operators. You may return the answer in any order.

The test cases are generated such that the output values fit in a 32-bit integer and the number of different results does not exceed 104.



Example 1:

Input: expression = "2-1-1"
Output: [0,2]
Explanation:
((2-1)-1) = 0
(2-(1-1)) = 2
Example 2:

Input: expression = "2*3-4*5"
Output: [-34,-14,-10,-10,10]
Explanation:
(2*(3-(4*5))) = -34
((2*3)-(4*5)) = -14
((2*(3-4))*5) = -10
(2*((3-4)*5)) = -10
(((2*3)-4)*5) = 10
"""
class Solution:
    def diffWaysToCompute(self, expression: str) -> list[int]:
        dp={}
        def solve(s):
            if s in dp:
                return dp[s]
            result=[]
            for i in range(len(s)):
                if s[i] in "+-*":
                    left=solve(s[:i])
                    right=solve(s[i+1:])
                    for l in left:
                        for r in right:
                            res=eval(f"{l}{s[i]}{r}")
                            result.append(res)
            if not result:
                dp[s]=[int(s)]
                return [int(s)]
            dp[s]=result
            return result
        return solve(expression)
obj=Solution()
res=obj.diffWaysToCompute("2-1-1")
print(res)


