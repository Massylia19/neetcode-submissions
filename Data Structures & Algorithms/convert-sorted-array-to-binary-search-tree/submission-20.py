class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def build(left: int, right: int) -> Optional[TreeNode]:
            # Base case: no elements left in this subarray
            if left > right:
                return None

            # Pick the middle element to keep the tree height-balanced
            mid = (left + right) // 2
            root = TreeNode(nums[mid])

            # Recursively build the left and right subtrees from the two halves
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(nums) - 1)
