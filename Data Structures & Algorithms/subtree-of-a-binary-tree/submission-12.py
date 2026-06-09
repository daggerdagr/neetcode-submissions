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

        # def serialize(root: Optional[TreeNode]):
        #     return serializeA(root)

        def serializeA(root: Optional[TreeNode]):
            if not root:
                return "#"
            return f"${root.val}{serializeA(root.left)}{serializeA(root.right)}"

        def serializeB(root: Optional[TreeNode]):
            if not root:
                return "#"
            return f"{serializeB(root.left)}|{serializeB(root.right)}|${root.val}"

        root_s = serializeB(root)
        subRoot_s = serializeB(subRoot)

        """
        0123456789
        rrrrrrrrrr len (10)
        ssssss     len(6)
            ssssss = last goal end_index is 9



        possib reasons it doesn't work because...
        in the case, subroot is spitting out a serialization id that exists in the serialization of root
        formula explores children first
        if any of the child in root is bigger than the corresponding child in subroot, we should catch it

        seems like the most important part if we're not using pre-order is marking nones as # -- makes sense, since we want to really show that there's no more childs after
        it's not as important when we're using pre-order because pre-order captures when the tree ends -- the next tree starts right after the root

        thoughts: I'm thinking it matters that we mark Nones for non-pre-order approach because post-order allows for a serialization where:
        [post order]
        root:
          B
         / \
        A   C
        A|C|B
        [instead of ##A|##C|B]
        contains the serialization for
          B
        B
        [#|#|B]
        and that doesn't match the goal of this problem

        if the subroot check is just for if the path exist, it might work

        """

        print("subRoot_s:", subRoot_s)
        print("root_s:", root_s)
        return subRoot_s in root_s
        

        """
            ex 1
            [val][serialize_left][serialize_right]
            root = $1$2$4##$5##$3##
            subroot: $2$4##$5##
            match: TRUE

            ex2
            root = $1$2$4$6#$5##$3
            subrot: $2$4$5
            match: FALSE

            q: why val, serialize left, serialize right? why not the serialization in the prob
            examples?
            a:
                prob examples' format: [val][first line][next line]
                this splits up the trees from each other
            
            how come serializing works? use your own words:
            each subroot in the tree has a serialization format
            in that used format, the format will match for trees that are the same
            easy to recurse with:
                the serialization format creates a value for each child that's
                    independent of its sibling
                you abs could've used [left][right][val], or [left][val][right]
            """