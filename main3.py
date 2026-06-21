class FlatIterator:
    """
    Итератор, который принимает список списков
    и возвращает их плоское представление,
    обрабатывающий списки с любым уровнем вложенности.
    """

    def __init__(self, list_of_list):
        # Основной стек для хранения пар
        # (итератор, элемент_из_которого_получен)
        self._stack = []
        # Инициализируем стек основным итератором
        self._stack.append((iter(list_of_list), None))

    def __iter__(self):
        # Итератор возвращает сам себя
        return self

    def __next__(self):
        # Пока в стеке есть элементы для обработки
        while self._stack:
            # Получаем верхний итератор из стека
            current_iterable = self._stack[-1][0]

            try:
                # Пытаемся получить следующий элемент из текущего итератора
                next_item = next(current_iterable)

                # Если элемент является списком, нам нужно в него углубиться
                if isinstance(next_item, list):
                    # Создаем итератор для вложенного списка
                    # и добавляем его в стек
                    self._stack.append((iter(next_item), next_item))
                    # Продолжаем цикл, чтобы сразу начать обход нового списка
                    continue

                # Если элемент не список, это искомое значение
                return next_item

            except StopIteration:
                # Если текущий итератор исчерпан, удаляем его из стека
                # и продолжаем цикл для итератора на уровень выше.
                self._stack.pop()
                continue

        # Если стек пуст и новых элементов нет, итерация завершена.
        raise StopIteration


def test_3():
    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]
    print(list(FlatIterator(list_of_lists_2)))

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()
