# First working solution
"""# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        max_depth = 0

        def preorder_traversal(r: TreeNode, level: int):
            nonlocal max_depth
            if r:
                level += 1
                max_depth = max(max_depth, level)
                print(r.val)

                preorder_traversal(r.left, level)

                preorder_traversal(r.right, level)

        preorder_traversal(root, 0)
        return max_depth
"""


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))
