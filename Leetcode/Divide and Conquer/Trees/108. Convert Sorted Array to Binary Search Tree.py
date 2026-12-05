"""
Given an integer array nums where the elements are sorted in ascending order, convert it to a height-balanced binary search tree.



Example 1:


Input: nums = [-10,-3,0,5,9]
Output: [0,-3,9,-10,null,5]
Explanation: [0,-10,5,null,-3,null,9] is also accepted
"""


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: list[int]) -> TreeNode | None:
        def solve(left, right):
            if left > right:
                return None
            mid = (left + right) // 2
            val = nums[mid]
            root = TreeNode(val)
            root.left = solve(left, mid - 1)
            root.right = solve(mid + 1, right)
            return root

        return solve(0, len(nums) - 1)
obj=Solution()
res=obj.sortedArrayToBST([-10,-3,0,5,9])
print(res)