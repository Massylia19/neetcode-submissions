class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        
        def dfs(node, target):
            if not node:
                return None

            if target < node.val:
                node.left = dfs(node.left, target)
            elif target > node.val:
                node.right = dfs(node.right, target)
            else:                
                # 0 ou 1 enfant (inchangé)
                if not node.left:
                    return node.right
                if not node.right:
                    return node.left

                # 2 enfants : on rattache node.left tout en bas à gauche de node.right
                curr = node.right
                while curr.left:
                    curr = curr.left
                curr.left = node.left
                
                return node.right

            return node
            
        return dfs(root, key)
