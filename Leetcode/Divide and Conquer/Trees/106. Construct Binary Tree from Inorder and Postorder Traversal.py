"""
Given two integer arrays inorder and postorder where inorder is the inorder traversal of a binary tree and postorder is the postorder traversal of the same tree, construct and return the binary tree.



Example 1:


Input: inorder = [9,3,15,20,7], postorder = [9,15,7,20,3]
Output: [3,9,20,null,null,15,7]
Example 2:

Input: inorder = [-1], postorder = [-1]
Output: [-1]


Constraints:

1 <= inorder.length <= 3000
postorder.length == inorder.length
-3000 <= inorder[i], postorder[i] <= 3000
inorder and postorder consist of unique values.
Each value of postorder also appears in inorder.
inorder is guaranteed to be the inorder traversal of the tree.
postorder is guaranteed to be the postorder traversal of the tree.
"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        idx={}
        in_idx={}
        for i in range(len(inorder)):
            idx[postorder[i]]=i
        for i in range(len(inorder)):
            in_idx[inorder[i]]=i
        def solve(left,right):
            if left>right:
                return None
            max_idx=-float("inf")
            for i in range(left,right+1):
                max_idx=max(max_idx,idx[inorder[i]])
            val=inorder[in_idx[postorder[max_idx]]]
            max_idx=in_idx[postorder[max_idx]]
            root=TreeNode(val)
            root.left=solve(left,max_idx-1)
            root.right=solve(max_idx+1,right)
            return root
        return solve(0,len(inorder)-1)
obj=Solution()
res=obj.buildTree([9,3,15,20,7],[9,15,7,20,3])
print(res)