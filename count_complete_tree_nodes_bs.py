# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        if root is None:
            return 0

        left_h = 0
        right_h = 0

        left = root
        right = root

        # Traverse left part of tree
        while left is not None:
            left_h += 1
            left = left.left

        while right is not None:
            right_h += 1
            right = right.right

        if left_h == right_h:
            return 2**left_h - 1
        
        return 1 + self.countNodes(root.left) + self.countNodes(root.right)