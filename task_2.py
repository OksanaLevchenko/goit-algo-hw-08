class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current_node, value):
        if value < current_node.value:
            if current_node.left is None:
                current_node.left = Node(value)
            else:
                self._insert(current_node.left, value)
        else:
            if current_node.right is None:
                current_node.right = Node(value)
            else:
                self._insert(current_node.right, value)


def sum_tree_values(root):
    """
    Завдання 2.
    Функція рахує суму всіх значень у дереві.

    Ідея проста:
    сума дерева = значення поточного вузла + сума лівої частини + сума правої частини.
    """
    if root is None:
        return 0

    left_sum = sum_tree_values(root.left)
    right_sum = sum_tree_values(root.right)

    return root.value + left_sum + right_sum


if __name__ == "__main__":
    tree = BinarySearchTree()

    values = [20, 10, 30, 5, 15, 25, 35]

    for value in values:
        tree.insert(value)

    result = sum_tree_values(tree.root)
    print("Сума всіх значень у дереві:", result)
