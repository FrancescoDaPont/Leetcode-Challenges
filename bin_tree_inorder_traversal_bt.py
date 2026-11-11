# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    nodes_traversed = []

    # It has O(n) time and space complexity
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result = []

        def helper(node: TreeNode | None):
            if not node: 
                return
            
            helper(node.left)
            result.append(node.val)
            helper(node.right)

        helper(root)
        return result