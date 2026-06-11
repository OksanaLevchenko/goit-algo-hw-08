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


def find_min_value(root):
    """
    Завдання 1.
    Функція знаходить найменше значення у двійковому дереві пошуку.

    У BST найменше значення завжди знаходиться зліва.
    Тому ми йдемо вліво, поки можемо.
    """
    if root is None:
        return None

    current = root

    while current.left is not None:
        current = current.left

    return current.value


if __name__ == "__main__":
    tree = BinarySearchTree()

    values = [20, 10, 30, 5, 15, 25, 35]

    for value in values:
        tree.insert(value)

    result = find_min_value(tree.root)
    print("Найменше значення у дереві:", result)
