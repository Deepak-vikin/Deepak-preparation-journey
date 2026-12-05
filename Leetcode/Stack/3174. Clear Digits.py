"""
You are given a string s.

Your task is to remove all digits by doing this operation repeatedly:

Delete the first digit and the closest non-digit character to its left.
Return the resulting string after removing all digits.

Note that the operation cannot be performed on a digit that does not have any non-digit character to its left.



Example 1:

Input: s = "abc"

Output: "abc"

Explanation:

There is no digit in the string.

Example 2:

Input: s = "cb34"

Output: ""

Explanation:

First, we apply the operation on s[2], and s becomes "c4".

Then we apply the operation on s[1], and s becomes "".
"""
class Solution:
    def clearDigits(self, s: str) -> str:
        stack=[]
        for ch in s:
            if not stack or not ch.isdigit():
                stack.append(ch) if not ch.isdigit() else None
            else:
                if ch.isdigit():
                    stack.pop()
        return "".join(stack)
obj=Solution()
res=obj.clearDigits("abc")
print(res)