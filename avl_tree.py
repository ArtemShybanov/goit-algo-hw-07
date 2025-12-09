'''
Declare AVLNode class and create main builder function
'''

class AVLNode:
    def __init__(self, key):
        self.key = key
        self.height = 1
        self.left = None
        self.right = None

    # Representation built on helper function
    def __str__(self):
        lines, *_ = self._display_aux()
        return "\n".join(lines)

    # helper print function
    def _display_aux(self):
        """
        Returns list of strings, width, height, and horizontal coordinate of the root. 
        """
        # No child
        if self.right is None and self.left is None:
            line = str(self.key)
            width = len(line)
            height = 1
            middle = width // 2
            return [line], width, height, middle

        # Only left child
        if self.right is None:
            lines, n, p, x = self.left._display_aux()
            s = str(self.key)
            u = len(s)
            first_line = (x + 1) * " " + (n - x - 1) * "_" + s
            second_line = x * " " + "/" + (n - x - 1 + u) * " "
            shifted_lines = [line + u * " " for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, n + u // 2

        # Only right child
        if self.left is None:
            lines, n, p, x = self.right._display_aux()
            s = str(self.key)
            u = len(s)
            first_line = s + x * "_" + (n - x) * " "
            second_line = (u + x) * " " + "\\" + (n - x - 1) * " "
            shifted_lines = [u * " " + line for line in lines]
            return [first_line, second_line] + shifted_lines, n + u, p + 2, u // 2

        # Two children
        left, n, p, x = self.left._display_aux()
        right, m, q, y = self.right._display_aux()
        s = str(self.key)
        u = len(s)
        first_line = (x + 1) * " " + (n - x - 1) * "_" + s + y * "_" + (m - y) * " "
        second_line = x * " " + "/" + (n - x - 1 + u + y) * " " + "\\" + (m - y - 1) * " "
        if p < q:
            left += [" " * n] * (q - p)
        elif q < p:
            right += [" " * m] * (p - q)
        zipped_lines = zip(left, right)
        lines = [first + u * " " + second for first, second in zipped_lines]
        return [first_line, second_line] + lines, n + m + u, max(p, q) + 2, n + u // 2



def get_height(node):
    if not node:
        return 0
    return node.height


def get_balance(node):
    if not node:
        return 0
    return get_height(node.left) - get_height(node.right)


def left_rotate(z):
    y = z.right
    t2 = y.left

    y.left = z
    z.right = t2

    z.height = 1 + max(get_height(z.left), get_height(z.right))
    y.height = 1 + max(get_height(y.left), get_height(y.right))

    return y


def right_rotate(y):
    x = y.left
    t3 = x.right

    x.right = y
    y.left = t3

    y.height = 1 + max(get_height(y.left), get_height(y.right))
    x.height = 1 + max(get_height(x.left), get_height(x.right))

    return x


def min_value_node(node):
    current = node
    while current.left is not None:
        current = current.left
    return current


def insert(root, key):
    if not root:
        return AVLNode(key)

    if key < root.key:
        root.left = insert(root.left, key)
    elif key > root.key:
        root.right = insert(root.right, key)
    else:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance = get_balance(root)

    # Left heavy
    if balance > 1:
        if key < root.left.key:
            return right_rotate(root) # Left Left
        else:
            root.left = left_rotate(root.left) # Left Right
            return right_rotate(root)

    # Right heavy
    if balance < -1:
        if key > root.right.key:
            return left_rotate(root) # Right Right
        else:
            root.right = right_rotate(root.right) # Right Left
            return left_rotate(root)

    return root


def delete_node(root, key):
    if not root:
        return root

    if key < root.key:
        root.left = delete_node(root.left, key)
    elif key > root.key:
        root.right = delete_node(root.right, key)
    else:
        if root.left is None:
            temp = root.right
            root = None
            return temp
        elif root.right is None:
            temp = root.left
            root = None
            return temp

        temp = min_value_node(root.right)
        root.key = temp.key
        root.right = delete_node(root.right, temp.key)

    if root is None:
        return root

    root.height = 1 + max(get_height(root.left), get_height(root.right))

    balance = get_balance(root)

    # Left heavy
    if balance > 1:
        if get_balance(root.left) >= 0:
            return right_rotate(root) # Left Left
        else:
            root.left = left_rotate(root.left) # Left Right
            return right_rotate(root)

    # Right heavy
    if balance < -1:
        if get_balance(root.right) <= 0:
            return left_rotate(root) # Right Right
        else:
            root.right = right_rotate(root.right) # Right Left
            return left_rotate(root)

    return root


def build_sample_tree():
    """Create the same AVL tree for all tasks."""
    keys = [25, 10, 40, -5, 20, 35, 50, 0, 15, 22, 30, 37, 45, 60, -10]
    root = None
    for key in keys:
        root = insert(root, key)
    return root


if __name__ == "__main__":
    root = build_sample_tree()
    print("AVL tree:")
    print(root)