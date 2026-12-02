"""
Given the root of a binary tree and an integer targetSum, return the number of paths where the sum of the values along the path equals targetSum.

The path does not need to start or end at the root or a leaf, but it must go downwards (i.e., traveling only from parent nodes to child nodes).

Example 1:

Input: root = [10,5,-3,3,2,null,11,3,-2,null,1], targetSum = 8
Output: 3
Explanation: The paths that sum to 8 are shown.
Example 2:

Input: root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22
Output: 3
"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: TreeNode | None, targetSum: int) -> int:
        count=0
        freq={0:1}
        pref=0
        def dfs(node):
            nonlocal count,pref
            if not node:
                return
            temp=pref
            pref+=node.val
            if pref-targetSum in freq:
                count+=freq[pref-targetSum]
            freq[pref]=freq.get(pref,0)+1
            if node.left:
                dfs(node.left)
            if node.right:
                dfs(node.right)
            if pref in freq:
                if freq[pref]>0:
                    freq[pref]-=1
                else:
                    del freq[pref]
            pref=temp
            return
        dfs(root)
        return count
obj=Solution()
res=obj.pathSum(root=None,targetSum=0)
print(res)