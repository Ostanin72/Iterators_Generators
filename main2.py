import types


def flat_generator(list_of_lists):
    """
    Генератор, который принимает список списков
    и возвращает их плоское представление.
    """
    # Обходим каждый подсписок во внешнем списке
    for sublist in list_of_lists:
        # Обходим каждый элемент в текущем подсписке
        for item in sublist:
            # Передаем (yield) элемент вызывающей стороне
            yield item


def test_2():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
    ):
        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]

    assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)


if __name__ == '__main__':
    test_2()
