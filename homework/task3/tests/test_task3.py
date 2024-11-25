from homework.task3.task3 import task3


class TestTask3:
    def test_basic_case(self):
        assert task3([1, 1, 2, 3, 4]) == 4  # 1 + 3 = 4

    def test_list_with_all_odds(self):
        assert task3([1, 3, 5, 7, 9]) == 25  # Sum of all unique odd numbers

    def test_list_with_duplicates(self):
        assert task3([1, 1, 3, 3, 5, 5]) == 9  # 1 + 3 + 5 = 9

    def test_list_with_negatives(self):
        assert (
            task3([-1, -3, 1, 3, 5]) == 9
        )  # Only positive odd numbers 1, 3, 5 are summed

    def test_list_with_even_numbers(self):
        assert task3([2, 4, 6, 8, 10]) == 0  # No odd numbers present

    def test_mixed_list(self):
        assert task3([0, 1, 2, 3, 4, 5, -7, -9, 11]) == 20  # 1 + 3 + 5 + 11 = 20

    def test_list_with_only_negatives(self):
        assert task3([-1, -3, -5, -7]) == 0  # No positive numbers to sum

    def test_empty_list(self):
        assert task3([]) == 0  # Empty list should return 0

    def test_large_numbers(self):
        assert task3([1001, 1003, 1005, 1001]) == 3009  # 1001 + 1003 + 1005
