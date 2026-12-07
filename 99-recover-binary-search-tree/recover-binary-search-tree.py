# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):

        def recoverTree(self, root):
            self.prev = None
            self.first = None
            self.second = None

            self.inorden(root)

            self.first.val, self.second.val = self.second.val, self.first.val

        def inorden(self, nodo):
            if nodo is None:
                return

            self.inorden(nodo.left)

            if self.prev is not None and self.prev.val > nodo.val:
                if self.first is None:
                    self.first = self.prev
                self.second = nodo
            self.prev = nodo

            self.inorden(nodo.right)

                