# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None:
            return []
        

        res = []
        q = deque([root])

        while q: 
            curr = []
            for i in range(len(q)):
                node = q.popleft()
                curr.append(node.val)

                if (node.left is not None):
                    q.append(node.left)

                if (node.right is not None):
                    q.append(node.right)
            res.append(curr)

        return res 



