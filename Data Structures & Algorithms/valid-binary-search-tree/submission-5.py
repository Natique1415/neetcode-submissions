# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True

        elements = []
        self.inorder_traversal(root, elements)
        for i in range(len(elements) - 1):
            if not (elements[i] < elements[i + 1]):
                return False
        return True

    def inorder_traversal(self, root: Optional[TreeNode], elements: list[int]):
        if root is None:
            return

        self.inorder_traversal(root.left, elements)
        elements.append(root.val)
        self.inorder_traversal(root.right, elements)
