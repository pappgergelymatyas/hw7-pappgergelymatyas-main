from homework.task8.task8 import task8


class TestTask8:
    def test_basic_case(self):
        assert task8([10, 15, 9, 38, 20], 2) == 20  # 20 / 2 = 10 (even)

    def test_no_valid_numbers(self):
        assert (
            task8([3, 5, 7, 9], 2) == 0
        )  # None result in an even number when divided by 2

    def test_single_valid_number(self):
        assert task8([4], 2) == 4  # 4 / 2 = 2 (even)

    def test_multiple_valid_numbers(self):
        assert task8([6, 8, 10, 14, 20], 2) == 20  # 20 / 2 = 10 (even)

    def test_divisor_greater_than_numbers(self):
        assert (
            task8([2, 3, 5], 10) == 0
        )  # No number divided by 10 results in an even number

    def test_with_negative_numbers(self):
        assert task8([-4, -8, -10, -20], 2) == -4  # -4 / 2 = -2 (even)

    def test_with_mixed_numbers(self):
        assert task8([0, 1, 4, 16, 25, 32], 4) == 32  # 32 / 4 = 8 (even)

    def test_empty_list(self):
        assert task8([], 3) == 0  # An empty list should return 0

    def test_all_numbers_divide_to_odd_results(self):
        assert task8([9, 15, 21], 3) == 0  # All numbers divide to odd results
