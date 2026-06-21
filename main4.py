import types


def flat_generator(nested_list):
    """
    Рекурсивный генератор,
    который принимает список списков
    и возвращает их плоское представление,
    обрабатывающий списки с любым уровнем вложенности.
    """
    for element in nested_list:
        # Если текущий элемент - это список, рекурсивно обрабатываем его
        if isinstance(element, list):
            # 'yield from' делегирует генерацию элементов из вложенного списка
            yield from flat_generator(element)
        else:
            # Если элемент не список, отдаем его
            yield element


def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()
