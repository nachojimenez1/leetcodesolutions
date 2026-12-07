# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def levelOrder(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: List[List[int]]
        """
        if root is None:
            return []
        self.res = []
        self.res.append([root.val])
        self.anadir(root.left, root.right, 1)
        return self.res

    def anadir(self, left, right, nivel):

        if len(self.res) == nivel:
            if left is not None and right is not None:
                self.res.append([left.val])
                self.res[nivel].append(right.val)
            elif left is not None:
                self.res.append([left.val])
            elif right is not None:
                self.res.append([right.val])

        else:
            if left is not None and right is not None:
                self.res[nivel].append(left.val)
                self.res[nivel].append(right.val)
            elif left is not None:
                self.res[nivel].append(left.val)
            elif right is not None:
                self.res[nivel].append(right.val)

        if left is not None:
            self.anadir(left.left, left.right, nivel+1)
        if right is not None:
            self.anadir(right.left, right.right, nivel+1)