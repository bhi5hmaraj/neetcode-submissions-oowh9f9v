# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:

    right_view_by_depth = {}

    def show_sideways(self, node, pad="", on_left=True):
        if node is None:
            return
        self.show_sideways(node.right, pad + ("│   " if on_left else "    "), False)
        print(pad + ("└── " if on_left else "┌── ") + str(node.val))
        self.show_sideways(node.left, pad + ("    " if on_left else "│   "), True)

    def visit(self, node, depth):
        if node == None:
            return

        if depth not in self.right_view_by_depth:
            self.right_view_by_depth[depth] = node.val
        
        print(node.val)
        print(self.right_view_by_depth)

        self.visit(node.right, depth + 1)
        self.visit(node.left, depth + 1)

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        self.right_view_by_depth = {}
        
        self.visit(root, 0)
        print(self.right_view_by_depth)
        self.show_sideways(root)

        return list(map(lambda x: x[1], sorted(self.right_view_by_depth.items())))
    

"""
    │   ┌── 3
└── 1
    └── 2
        └── 4
            └── 5
"""