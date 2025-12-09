"""
Compute the sum of all keys in AVL tree
"""

from avl_tree import build_sample_tree, AVLNode

def sum_values(node: AVLNode) -> int:
    
    if node is None:
        return 0
    return node.key + sum_values(node.left) + sum_values(node.right)


if __name__ == "__main__":
    root = build_sample_tree()
    print("AVL tree:")
    print(root)

    total = sum_values(root)
    print("\n Sum of all values in the tree:", total, "\n")