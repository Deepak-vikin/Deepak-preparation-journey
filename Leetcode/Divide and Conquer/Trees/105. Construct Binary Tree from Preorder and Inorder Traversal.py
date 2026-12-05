"""
Given two integer arrays preorder and inorder where preorder is the preorder traversal of a binary tree and inorder is the inorder traversal of the same tree, construct and return the binary tree.



Example 1:


Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
Output: [3,9,20,null,null,15,7]
"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        idx={}
        for i in range(len(inorder)):
            idx[inorder[i]]=i
        i=0
        def solve(left,right):
            nonlocal i
            if left>right:
                return None
            val=preorder[i]
            i+=1
            tree=TreeNode(val)
            m=idx[val]
            tree.left=solve(left,m-1)
            tree.right=solve(m+1,right)
            return tree
        return solve(0,len(inorder)-1)
obj=Solution()
res=obj.buildTree([3,9,20,15,7],[9,3,15,20,7])
print(res)
