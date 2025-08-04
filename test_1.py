from FlatIterator import FlatIterator

def test_1():
    print("The test set 1: FlatIterator")
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'h', False],
        [1, 2, None]
    ]

    try:
        for flat_iterator_item, check_item in zip(FlatIterator(list_of_lists_1), ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]):
            assert flat_iterator_item == check_item
        print("Test 1 - Passed")
    except AssertionError:
        print('Test 1 - The test failed')

    try:
        for flat_iterator_item, check_item in zip(FlatIterator(list_of_lists_1), [['a', 'b', 'c'], ['a', 'b', 'c', 'd', 'e', 'f', 'h', False], ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]]):
            assert flat_iterator_item == check_item
        print("Test 2 - Passed")
    except AssertionError:
        print('Test 2 - The test failed')

    try:
        list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None]
        print("Test 3 - Passed")
    except AssertionError:
        print('Test 3 - The test failed')

