from task_1 import BinarySearchTree, find_min_value
from task_2 import sum_tree_values
from task_3 import min_connection_cost


# Це головний файл, який запускає всі 3 завдання разом.

values = [20, 10, 30, 5, 15, 25, 35]

tree = BinarySearchTree()

for value in values:
    tree.insert(value)

print("Завдання 1")
print("Значення дерева:", values)
print("Найменше значення:", find_min_value(tree.root))
print()

print("Завдання 2")
print("Сума всіх значень:", sum_tree_values(tree.root))
print()

print("Завдання 3")
cables = [4, 3, 2, 6]
total_cost, steps = min_connection_cost(cables)

print("Довжини кабелів:", cables)
print("Порядок з'єднання:")

for first, second, cost in steps:
    print(f"{first} + {second} = {cost}")

print("Мінімальні загальні витрати:", total_cost)
