# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        prev: TreeNode | None = None
        first: TreeNode | None = None
        second: TreeNode | None = None

        def inOrderTrav(r: TreeNode | None):
            nonlocal prev, first, second
            if r:
                inOrderTrav(r.left)

                if prev is not None and not r.val > prev.val:
                    if first is None:
                        first = prev
                    second = r

                prev = r
                inOrderTrav(r.right)

        inOrderTrav(root)

        if first and second:
            first.val, second.val = second.val, first.val
