"""
Return the maximum key in AVL tree
"""

from avl_tree import build_sample_tree, AVLNode


def find_max(node: AVLNode) -> int:
    
    if node is None:
        raise ValueError("Tree is empty")

    current = node
    while current.right is not None:
        current = current.right
    return current.key


if __name__ == "__main__":
    root = build_sample_tree()
    print("AVL tree:")
    print(root)

    max_value = find_max(root)
    print("\n Maximum value in the tree:", max_value, "\n")