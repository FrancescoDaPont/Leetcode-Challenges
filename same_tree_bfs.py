# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


""" # Approach works only for trees with different values in nodes
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        p_list = []
        q_list = []

        # Go left, root, right
        def inOrderTraversal(root: TreeNode, tree_list: list):
            print(root)
            if root:
                inOrderTraversal(root.left, tree_list)

                # Visit node, append it to list
                tree_list.append(root.val if root.val else -1)

                inOrderTraversal(root.right, tree_list)

            else:
                tree_list.append(-1)

        inOrderTraversal(p, p_list)
        inOrderTraversal(q, q_list)

        print(p_list, q_list)

        return p_list == q_list"""


class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:
        if not p and not q:
            return True

        if not p or not q or p.val != q.val:
            return False

        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
