from homework.task2.task2 import task2


class TestTask2:
    def test_basic_case(self):
        assert task2([1, 2, 3]) == 6  # 2 * 3 = 6

    def test_list_with_duplicates(self):
        assert task2([1, 5, 5, 3]) == 25  # 5 * 5 = 25

    def test_negative_numbers(self):
        assert task2([-10, -3, -2, 5, 7]) == 35  # 5 * 7 = 35

    def test_mixed_positive_and_negative(self):
        assert task2([-10, 3, 5, 7, -2]) == 35  # 7 * 5 = 35

    def test_two_element_list(self):
        assert task2([8, 3]) == 24  # 8 * 3 = 24

    def test_large_numbers(self):
        assert task2([1000, 2000, 3000, 4000]) == 12000000  # 3000 * 4000 = 12000000

    def test_list_with_zeros(self):
        assert task2([0, 0, 2, 3, 5]) == 15  # 3 * 5 = 15

    def test_single_value_repeated(self):
        assert task2([10, 10, 10]) == 100  # 10 * 10 = 100

    def test_list_with_only_negatives(self):
        assert task2([-5, -3, -7, -2]) == 35  # -7 * -5 = 35

    def test_small_list(self):
        assert task2([1]) == 0  # Only one number, cannot form a pair

    def test_empty_list(self):
        assert task2([]) == 0  # Empty list should return 0
