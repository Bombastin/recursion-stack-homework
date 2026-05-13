def factorial(n):
    """
    Рекурсивное вычисление факториала числа n.
    """
    if n < 0:
        raise ValueError("Факториал не определён для отрицательных чисел")

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


def recursive_sum(numbers):
    """
    Рекурсивное вычисление суммы элементов списка.
    Базовый случай: пустой список.
    """
    if len(numbers) == 0:
        return 0

    return numbers[0] + recursive_sum(numbers[1:])


def recursive_binary_search(numbers, target, left=0, right=None):
    """
    Рекурсивный бинарный поиск.
    Возвращает индекс элемента или -1, если элемент не найден.
    """
    if right is None:
        right = len(numbers) - 1

    if left > right:
        return -1

    middle = (left + right) // 2

    if numbers[middle] == target:
        return middle

    if target < numbers[middle]:
        return recursive_binary_search(numbers, target, left, middle - 1)

    return recursive_binary_search(numbers, target, middle + 1, right)


class Stack:
    """
    Класс Stack реализует структуру данных стек.
    Стек работает по принципу LIFO: последний вошёл — первый вышел.
    """

    def __init__(self):
        self.items = []

    def push(self, item):
        """
        Добавляет элемент в стек.
        """
        self.items.append(item)

    def pop(self):
        """
        Удаляет и возвращает верхний элемент стека.
        """
        if self.is_empty():
            return None

        return self.items.pop()

    def peek(self):
        """
        Возвращает верхний элемент стека без удаления.
        """
        if self.is_empty():
            return None

        return self.items[-1]

    def is_empty(self):
        """
        Проверяет, пуст ли стек.
        """
        return len(self.items) == 0

    def __str__(self):
        return str(self.items)


def main():
    result_lines = []

    result_lines.append("Рекурсия и стек")
    result_lines.append("=" * 45)
    result_lines.append("")

    result_lines.append("1. Рекурсивное вычисление факториала")
    result_lines.append("-" * 45)

    factorial_numbers = [0, 1, 5, 7]

    for number in factorial_numbers:
        result_lines.append(f"factorial({number}) = {factorial(number)}")

    result_lines.append("")

    result_lines.append("2. Рекурсивное вычисление суммы списка")
    result_lines.append("-" * 45)

    test_lists = [
        [],
        [1],
        [1, 2, 3, 4, 5],
        [10, 20, 30, 40]
    ]

    for numbers in test_lists:
        result_lines.append(f"Список: {numbers}, сумма: {recursive_sum(numbers)}")

    result_lines.append("")

    result_lines.append("3. Рекурсивный бинарный поиск")
    result_lines.append("-" * 45)

    sorted_numbers = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91]

    targets = [2, 23, 91, 100]

    result_lines.append(f"Отсортированный список: {sorted_numbers}")

    for target in targets:
        index = recursive_binary_search(sorted_numbers, target)

        if index != -1:
            result_lines.append(f"Элемент {target} найден. Индекс: {index}")
        else:
            result_lines.append(f"Элемент {target} не найден. Результат: {index}")

    result_lines.append("")

    result_lines.append("4. Проверка класса Stack")
    result_lines.append("-" * 45)

    stack = Stack()

    result_lines.append(f"Стек пустой? {stack.is_empty()}")

    stack.push(10)
    stack.push(20)
    stack.push(30)

    result_lines.append(f"После push(10), push(20), push(30): {stack}")
    result_lines.append(f"Верхний элемент peek(): {stack.peek()}")
    result_lines.append(f"Стек пустой? {stack.is_empty()}")
    result_lines.append(f"Удаляем элемент pop(): {stack.pop()}")
    result_lines.append(f"Стек после pop(): {stack}")
    result_lines.append(f"Верхний элемент после pop(): {stack.peek()}")

    stack.pop()
    stack.pop()

    result_lines.append(f"Стек после удаления всех элементов: {stack}")
    result_lines.append(f"Стек пустой? {stack.is_empty()}")
    result_lines.append(f"pop() для пустого стека: {stack.pop()}")
    result_lines.append(f"peek() для пустого стека: {stack.peek()}")

    with open("results.txt", "w", encoding="utf-8") as file:
        file.write("\n".join(result_lines))

    print("\n".join(result_lines))


if __name__ == "__main__":
    main()
