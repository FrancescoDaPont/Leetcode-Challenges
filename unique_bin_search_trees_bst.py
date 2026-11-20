# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


# For n=19 does not work, memory limit exceeded
# Key Idea:Counting unique BSTs using Catalan numbers via Dynamic Programming.
# Consider:Can you count the possibilities mathematically without actually building
# every single tree?
"""class Solution:
    def numTrees(self, n: int) -> int:
        if n == 0:
            return 1

        memo = {}

        def generate_trees(start, end):
            if (start, end) in memo:
                return memo[(start, end)]
            trees = []

            if start > end:
                trees.append(None)
                return trees

            for root_val in range(start, end + 1):
                left_trees = generate_trees(start, root_val - 1)
                right_trees = generate_trees(root_val + 1, end)

                for left_tree in left_trees:
                    for right_tree in right_trees:
                        root = TreeNode(root_val, left_tree, right_tree)
                        trees.append(root)

            memo[(start, end)] = trees
            return trees

        trees_list = generate_trees(1, n)
        return len(trees_list)
"""


# Actual solution, independent from the actual trees.
# Unique trees of n nodes following sequence 1 to n
# follow Catalan numbers
class Solution:
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1

        for nodes in range(1, n + 1):
            for root in range(1, nodes + 1):
                left_ways = dp[root - 1]
                right_ways = dp[nodes - root]
                dp[nodes] += left_ways * right_ways

        return dp[n]
