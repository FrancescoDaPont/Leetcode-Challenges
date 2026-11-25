from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(
        self,
        inorder: list[int],
        postorder: list[int],
    ) -> TreeNode | None:

        postorder = deque(postorder)

        def build(postorder, inorder):
            if inorder:
                idx: int = inorder.index(postorder.pop())
                root = TreeNode(inorder[idx])

                root.right = build(postorder, inorder[idx + 1 :])
                root.left = build(postorder, inorder[:idx])

                return root

        return build(postorder, inorder)
