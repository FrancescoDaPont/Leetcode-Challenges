from collections import deque


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def levelOrderBottom(self, root: TreeNode | None) -> list[list[int]]:
        res = deque()

        if root is None:
            return []

        q = deque()
        q.append(root)

        while q:
            size = len(q)
            same_level = []

            for _ in range(size):
                node: TreeNode = q.popleft()

                same_level.append(node.val)

                if node.left is not None:
                    q.append(node.left)
                if node.right is not None:
                    q.append(node.right)

            res.appendleft(same_level)

        return list(res)
