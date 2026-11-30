"""
You are given a string s of lowercase English letters and an integer array shifts of the same length.

Call the shift() of a letter, the next letter in the alphabet, (wrapping around so that 'z' becomes 'a').

For example, shift('a') = 'b', shift('t') = 'u', and shift('z') = 'a'.
Now for each shifts[i] = x, we want to shift the first i + 1 letters of s, x times.

Return the final string after all such shifts to s are applied.



Example 1:

Input: s = "abc", shifts = [3,5,9]
Output: "rpl"
Explanation: We start with "abc".
After shifting the first 1 letters of s by 3, we have "dbc".
After shifting the first 2 letters of s by 5, we have "igc".
After shifting the first 3 letters of s by 9, we have "rpl", the answer.
Example 2:

Input: s = "aaa", shifts = [1,2,3]
Output: "gfd"
"""
class Solution:
    def shiftingLetters(self, s: str, shifts: list[int]) -> str:
        lst=list(s)
        suff=[0]*len(shifts)
        suff[-1]=shifts[-1]
        for i in range(len(shifts)-2,-1,-1):
            suff[i]=suff[i+1]+shifts[i]
        for i in range(len(shifts)):
            lst[i]=chr((ord(lst[i]) - 97 + suff[i]) % 26 + 97)
        return "".join(lst)
obj=Solution()
res=obj.shiftingLetters("aaa",[1,2,3])
print(res)