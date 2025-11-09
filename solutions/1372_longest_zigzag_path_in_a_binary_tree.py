# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.ans = 0

    def longestZigZag(self, root: Optional[TreeNode]) -> int:

        def helper(node, cur, came_from_right):
            if not node:
                return

            self.ans = max(self.ans, cur)

            if came_from_right:
                helper(node.left, cur + 1, False)
                helper(node.right, 1, True)
            else:
                helper(node.right, cur + 1, True)
                helper(node.left, 1, False)

        if not root:
            return 0
        helper(root.left, 0, False)
        helper(root.right, 0, True)

        return self.ans
