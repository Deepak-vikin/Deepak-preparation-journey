"""
For a string sequence, a string word is k-repeating if word concatenated k times is a substring of sequence. The word's maximum k-repeating value is the highest value k where word is k-repeating in sequence. If word is not a substring of sequence, word's maximum k-repeating value is 0.

Given strings sequence and word, return the maximum k-repeating value of word in sequence.



Example 1:

Input: sequence = "ababc", word = "ab"
Output: 2
Explanation: "abab" is a substring in "ababc".
Example 2:

Input: sequence = "ababc", word = "ba"
Output: 1
Explanation: "ba" is a substring in "ababc". "baba" is not a substring in "ababc".
"""
class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        n=len(sequence)
        dp=[-1]*len(sequence)
        def solve(i):
            if i==n:
                return 0
            if dp[i]!=-1:
                return dp[i]
            count=0
            for j in range(i,len(sequence)):
                if sequence[i:j+1]==word:
                    count=1+solve(j+1)
            dp[i]=count
            return count
        count=0
        for i in range(len(sequence)):
            count=max(count,solve(i))
        return count
obj=Solution()
res=obj.maxRepeating("abc","ab")
print(res)