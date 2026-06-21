class FlatIterator:
    """
    Итератор, который принимает список списков
    и возвращает их плоское представление.
    """
    def __init__(self, list_of_list):
        # Инициализируем внешний итератор для обхода списка списков.
        self.outer_iter = iter(list_of_list)
        # На старте внутренний итератор пуст.
        # Он будет создан при первом вызове __next__.
        self.inner_iter = iter([])

    def __iter__(self):
        # Объект итератора сам является итерируемым объектом.
        return self

    def __next__(self):
        # Бесконечный цикл для поиска следующего доступного элемента.
        while True:
            try:
                # Пытаемся получить элемент из текущего внутреннего итератора.
                return next(self.inner_iter)
            except StopIteration:
                # Если текущий внутренний итератор закончился,
                # переходим к следующему подсписку.
                try:
                    next_inner_list = next(self.outer_iter)
                    self.inner_iter = iter(next_inner_list)

                except StopIteration:
                    # Если внешний итератор тоже закончился,
                    # больше элементов нет.
                    raise StopIteration


def test_1():

    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]


if __name__ == '__main__':
    test_1()
