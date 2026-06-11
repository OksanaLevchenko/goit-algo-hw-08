import heapq


def min_connection_cost(cables):
    """
    Завдання 3.
    Функція знаходить мінімальні витрати на з'єднання кабелів.

    Щоб витрати були мінімальні, треба кожного разу з'єднувати
    два найкоротші кабелі. Для цього зручно використовувати купу heapq.
    """
    if len(cables) <= 1:
        return 0, []

    heap = cables.copy()
    heapq.heapify(heap)

    total_cost = 0
    steps = []

    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        cost = first + second
        total_cost += cost

        steps.append((first, second, cost))

        heapq.heappush(heap, cost)

    return total_cost, steps


if __name__ == "__main__":
    cables = [4, 3, 2, 6]

    total_cost, steps = min_connection_cost(cables)

    print("Довжини кабелів:", cables)
    print("Порядок з'єднання:")

    for first, second, cost in steps:
        print(f"{first} + {second} = {cost}")

    print("Мінімальні загальні витрати:", total_cost)
