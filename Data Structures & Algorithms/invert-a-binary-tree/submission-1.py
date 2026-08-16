# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        if root is None:
            return None

        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root

    def lrr(self, root: Optional[TreeNode], nodes: List[TreeNode]):
        if root is None:
            return

        self.lrr(root.left, nodes)
        nodes.append(root)
        self.lrr(root.right, nodes)

    def rrl(self, root: Optional[TreeNode], nodes: List[TreeNode]):
        if root is None:
            return

        self.rrl(root.right, nodes)
        nodes.append(root)
        self.rrl(root.left, nodes)
