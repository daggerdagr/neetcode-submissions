# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        """
        find a subtree whose root is the same as target subroot

        once you find the potential match tree:
            (don't forget that there might be multiple possible matches - but dw about optimizations for now)
            compare that potential match tree with the subroot
        
            if curr node's val matches
                check for EQUALITY curr node's left to subroots left, same with right
                if not true, return false

            actually i wonder if you can just call isSubtree on every node
                you CAN'T, isSubtree is true for subroots that are away from the root of the tree - that doesn't work here

        """

        if not root:
            return not subRoot ## check back if this is the expected answer

        if self.isSame(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

        
    def isSame(self, treeA: Optional[TreeNode], treeB: Optional[TreeNode]):
        if not treeA and not treeB:
            return True
        
        if not treeA or not treeB:
            return False
        
        return treeA.val == treeB.val and self.isSame(treeA.left, treeB.left) and self.isSame(treeA.right, treeB.right)