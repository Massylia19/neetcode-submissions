# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        res = []
        #parcourir tout l'arbre 
        def dfs(node):
            if not node: 
                return 
            dfs(node.left)
            res.append(node)
            dfs(node.right)
        dfs(root)

        #savoir ou l'insérer
        left = 0 
        right = len(res) 
        while left < right:
            mid = (left + right) // 2 
            if val < res[mid].val:
                right = mid 
            else:
                left = mid + 1 
        res.insert(left, TreeNode(val))
        #reconstruire l'arbre
        def build_tree(nodes):
            if not nodes:
                return None
            mid = len(nodes) // 2
            root_node = nodes[mid]                     
            root_node.left = build_tree(nodes[:mid])   
            root_node.right = build_tree(nodes[mid+1:]) 
            return root_node

        #retorune l'arbre construit 
        return build_tree(res)
