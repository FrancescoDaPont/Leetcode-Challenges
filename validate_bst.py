# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        if not root:
            return True
        last_node = None

        val_to_ret = True

        def inOrderTrav(r: TreeNode):
            nonlocal last_node, val_to_ret
            if r:
                inOrderTrav(r.left)
                if last_node is not None and not r.val > last_node:
                    val_to_ret = False
                    return
                last_node = r.val
                inOrderTrav(r.right)

        inOrderTrav(root)
        return val_to_ret
