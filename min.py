"""
Return the maximum key in AVL tree
"""

from avl_tree import build_sample_tree, AVLNode


def find_min(node: AVLNode) -> int:
    if node is None:
        raise ValueError("Tree is empty")

    current = node
    while current.left is not None:
        current = current.left
    return current.key


if __name__ == "__main__":
    root = build_sample_tree()
    print("AVL tree:")
    print(root)

    min_value = find_min(root)
    print("\n Minimum value in the tree:", min_value, "\n")