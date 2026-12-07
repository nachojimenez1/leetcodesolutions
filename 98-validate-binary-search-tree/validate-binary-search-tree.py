# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isValidBSTaux(self, root, minn, maxx):
        if root is None:
            return True
        if root.val <= minn or root.val >= maxx:
            return False
        return self.isValidBSTaux(root.left, minn, root.val) and self.isValidBSTaux(root.right, root.val, maxx)

    def isValidBST(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        return self.isValidBSTaux(root, -2**31-1, 2**31)
        
    
