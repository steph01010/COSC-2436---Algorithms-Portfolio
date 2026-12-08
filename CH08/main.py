"""
Lab: "Out of Balance" -- Binary Search Trees and Why Shape Matters

Part 1: Build a working BST (insert, search, height, in_order)
Part 2: Watch a BST degenerate into a linked list on sorted input
Part 3: Rotate to fix it (single rotations you implement, double
        rotations provided pre-written, then avl_insert)

Determinism note: every value in this file is hardcoded. No randomness,
no file I/O -- so results (heights, comparison counts) are always the
same every time you run this file.
"""


class BSTNode:
    """A single node in a binary search tree."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# ---------------------------------------------------------------------------
# PART 1: Build a working BST
# ---------------------------------------------------------------------------

def insert(root, value):
    """
    Recursively insert `value` into the BST rooted at `root`.
    Returns the (possibly new) root of this subtree.
    """
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = insert(root.left, value)
    else:
        root.right = insert(root.right, value)

    return root


def search(root, value):
    """
    Search for `value` starting at `root`.
    Returns a tuple: (found, comparisons).

    Searching a BST is similar to binary search because both compare
    values to decide whether to go left or right. A BST follows child
    pointers instead of using array indexes.
    """
    comparisons = 0
    current = root

    while current is not None:
        comparisons += 1

        if current.value == value:
            return (True, comparisons)

        elif value < current.value:
            current = current.left

        else:
            current = current.right

    return (False, comparisons)


def height(root):
    """
    Return the height of the tree rooted at `root`.
    An empty tree (None) has height 0. A single node has height 1.
    """
    if root is None:
        return 0

    return 1 + max(height(root.left), height(root.right))


def in_order(root, result=None):
    """
    In-order traversal (left, node, right). Returns a list of values in
    sorted order.
    """
    if result is None:
        result = []

    if root is None:
        return result

    in_order(root.left, result)
    result.append(root.value)
    in_order(root.right, result)

    return result


# ---------------------------------------------------------------------------
# PART 2: Watch it degenerate (constructed counterexample)
# ---------------------------------------------------------------------------

def compare_bst_shapes():
    """
    Build TWO trees from the SAME twelve values:
      - Tree A: values inserted in the mixed order given below
      - Tree B: the SAME values, inserted in already-sorted order

    Print for both trees:
      - height
      - in-order traversal (these should come out IDENTICAL -- that's the point)
      - comparisons needed to search for the LARGEST value

    Tree B should end up looking like a linked list wearing a tree costume.
    """
    mixed_order = [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65]
    sorted_order = sorted(mixed_order)
    largest_value = max(mixed_order)

    tree_a = None
    tree_b = None

    for value in mixed_order:
        tree_a = insert(tree_a, value)

    for value in sorted_order:
        tree_b = insert(tree_b, value)

    print("Tree A height:", height(tree_a))
    print("Tree B height:", height(tree_b))

    print("Tree A in-order:", in_order(tree_a))
    print("Tree B in-order:", in_order(tree_b))

    found, comparisons_a = search(tree_a, largest_value)
    found, comparisons_b = search(tree_b, largest_value)

    print("Tree A search comparisons for largest value:", comparisons_a)
    print("Tree B search comparisons for largest value:", comparisons_b)

    # Sorted input creates the worst-case BST because each new value is
    # larger than the previous one, causing every node to be added to the
    # right. Tree B eventually becomes like a linked list.
    return tree_a, tree_b


# ---------------------------------------------------------------------------
# PART 3: Rotate to fix it
# ---------------------------------------------------------------------------

def balance_factor(node):
    """
    Return height(left subtree) - height(right subtree) for `node`.
    A balanced AVL node has a balance factor of -1, 0, or 1.
    """
    if node is None:
        return 0

    return height(node.left) - height(node.right)


def rotate_right(node):
    r"""
    Single RIGHT rotation (fixes the LL case).

         Before:              After:

        30 (node)              20 (pivot)
       /                      /  \
      20 (pivot)             10   30 (node)
     /
    10
    """
    pivot = node.left
    node.left = pivot.right
    pivot.right = node

    return pivot


def rotate_left(node):
    r"""
    Single LEFT rotation (fixes the RR case).

        Before:                        After:
          10 (node)                     20 (pivot)
             \                        /    \
             20 (pivot)         10 (node)   15
             /   \                            \
            15     25                           25
    """
    pivot = node.right
    node.right = pivot.left
    pivot.left = node

    return pivot


def rotate_left_right(node):
    """
    Double rotation for the LR case (pre-written for you):
    rotate node.left LEFT first, then rotate node RIGHT.
    """
    node.left = rotate_left(node.left)
    return rotate_right(node)


def rotate_right_left(node):
    """
    Double rotation for the RL case (pre-written for you):
    rotate node.right RIGHT first, then rotate node LEFT.
    """
    node.right = rotate_right(node.right)
    return rotate_left(node)


def avl_insert(root, value):
    """
    Insert `value` like a normal BST insert, then rebalance on the way
    back up using rotations so the tree's height stays close to log2(n).

    Scope for this lab: implement the LL and RR (single rotation) cases
    yourself; the LR and RL (double rotation) cases are already wired up
    above using rotate_left_right / rotate_right_left.
    """
    if root is None:
        return BSTNode(value)

    if value < root.value:
        root.left = avl_insert(root.left, value)
    else:
        root.right = avl_insert(root.right, value)

    balance = balance_factor(root)

    # LL case
    if balance > 1 and value < root.left.value:
        return rotate_right(root)

    # RR case
    if balance < -1 and value > root.right.value:
        return rotate_left(root)

    # LR case
    if balance > 1 and value > root.left.value:
        return rotate_left_right(root)

    # RL case
    if balance < -1 and value < root.right.value:
        return rotate_right_left(root)

    return root


def avl_demo():
    """
    Re-insert the SAME sorted values from Part 2 (the worst case for a
    plain BST) but this time using avl_insert instead of insert.
    Print the resulting height and compare it to Part 2's Tree B height.
    """
    sorted_order = sorted([50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45, 65])
    avl_root = None

    for value in sorted_order:
        avl_root = avl_insert(avl_root, value)

    print("AVL tree height after sorted insertion:", height(avl_root))


# ---------------------------------------------------------------------------
# REFLECTION
# ---------------------------------------------------------------------------

def print_reflection():
    """
    Compare search/insert cost for a sorted array, linked list,
    and balanced BST, then explain why databases use tree indexes.
    """
    # Sorted array   - search: O(log n)   insert: O(n)
    # Linked list    - search: O(n)       insert: O(1) 
    # Balanced BST   - search: O(log n)   insert: O(log n)
    #
    # Databases use tree indexes because they allow data to be searched and inserted efficiently. A sorted array can search quickly, but
    # inserting data may require shifting many elements.
    print("See comments above for the reflection table.")


def main():
    print("=== PART 1: Basic BST operations ===")
    root = None
    starter_values = [50, 30, 70, 20, 40]
    for v in starter_values:
        root = insert(root, v)
    print(in_order(root))
    print(height(root))
    found, comparisons = search(root, 40)
    print(found)
    print(comparisons)

    print("=== PART 2: Same values, different insertion order ===")
    compare_bst_shapes()

    print("=== PART 3: AVL rotations fix the shape ===")
    avl_demo()

    print("=== REFLECTION ===")
    print_reflection()


if __name__ == "__main__":
    main()
