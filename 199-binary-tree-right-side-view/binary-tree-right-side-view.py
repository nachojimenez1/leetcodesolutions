# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def rightSideView(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[int]
        """
        if root is None:
            return []

        self.res = [root.val]
        self.level = 0
        self._aux(root, 1)

        return self.res

    def _aux(self, node, level):

        if node.right is not None and self.level < level:
            self.res.append(node.right.val)
            self.level += 1
        elif node.left is not None and self.level < level:
            self.res.append(node.left.val)
            self.level += 1

        if node.right is not None:
            self._aux(node.right, level+1)
        if node.left is not None:
            self._aux(node.left, level+1)

        return
        

