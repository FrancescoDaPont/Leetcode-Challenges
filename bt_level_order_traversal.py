# Definition for a binary tree node.
import collections


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# First personal sol, it works! It's faster only than 35% of the solutions
"""class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []

        # Handle empty tree
        if root is None:
            return res

        q = deque()
        q.append((root, 0))

        while q:
            size = len(q)

            for _ in range(size):
                node, d = q.popleft()

                # res.append(node.val) # conventional bfs
                if not res or d > len(res) - 1:
                    res.append([node.val])
                else:
                    res[d].append(node.val)

                if node.left is not None:
                    q.append((node.left, d + 1))

                if node.right is not None:
                    q.append((node.right, d + 1))

        return res"""


# More polished sol, no useless checks
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []

        if not root:
            return res

        q = collections.deque()
        q.append(root)

        while q:
            same_level = []

            for _ in range(len(q)):
                node = q.popleft()
                same_level.append(node.val)

                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)

            res.append(same_level)

        return res
