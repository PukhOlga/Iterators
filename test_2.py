from flat_generator import flat_generator
import types
def test_2():
    print("The test set 2: Flat Generator")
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

    try:
        for flat_iterator_item, check_item in zip(flat_generator(list_of_lists_1), ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]):
            assert flat_iterator_item == check_item
        print("Test 1 - Passed")
    except AssertionError:
        print('Test 1 - The test failed')

    try:
        for flat_iterator_item, check_item in zip(flat_generator(list_of_lists_1), [['a', 'b', 'c'], ['a', 'b', 'c', 'd', 'e', 'f', 'h', False], ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]]):
            assert flat_iterator_item == check_item
        print("Test 2 - Passed")
    except AssertionError:
        print('Test 2 - The test failed')

    try:
        list(flat_generator(list_of_lists_1)) != ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
        print("Test 3 - Passed")
    except AssertionError:
        print('Test 3 - The test failed')

    try:
        assert isinstance(flat_generator(list_of_lists_1), types.GeneratorType)
        print("Test 4 - Passed")
    except AssertionError:
        print('Test 4 - The test failed')