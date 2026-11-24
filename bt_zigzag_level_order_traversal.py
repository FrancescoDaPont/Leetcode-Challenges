from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        zig_zag = False

        if root is None:
            return res

        q = deque()
        q.append(root)

        while q:
            same_level = []

            for _ in range(len(q)):
                node: TreeNode = q.popleft()
                same_level.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            if zig_zag:
                same_level.reverse()

            res.append(same_level)
            zig_zag = not zig_zag

        return res
