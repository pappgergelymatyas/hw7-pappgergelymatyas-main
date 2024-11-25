from homework.task5.task5 import task5


class TestTask5:
    def test_basic_case(self):
        assert (
            task5([10, 20, 7, 15]) == 15
        )  # 15 is the largest with digits in ascending order

    def test_no_ascending_number(self):
        assert (
            task5([32, 543, 9871, 654]) == 0
        )  # No numbers with digits in ascending order

    def test_single_digit_numbers(self):
        assert (
            task5([1, 2, 3, 9]) == 9
        )  # Single-digit numbers are always in ascending order

    def test_large_numbers(self):
        assert (
            task5([1234, 2345, 3456, 4567, 5432]) == 4567
        )  # 4567 is the largest with ascending digits

    def test_list_with_duplicates(self):
        assert task5([111, 222, 333, 222]) == 333  # Check handling of duplicates

    def test_negative_numbers(self):
        assert (
            task5([-123, -234, 123, 345]) == 345
        )  # Only positive numbers should be considered

    def test_all_ascending_numbers(self):
        assert (
            task5([12, 23, 34, 45]) == 45
        )  # All numbers are ascending, return the largest

    def test_mixed_digits_order(self):
        assert (
            task5([135, 531, 246, 321]) == 246
        )  # Only 135 and 246 are ascending; 246 is larger

    def test_large_input(self):
        assert (
            task5([102, 203, 405, 6789, 7890, 123456789]) == 123456789
        )  # Test with large input

    def test_empty_list(self):
        assert task5([]) == 0  # An empty list should return 0
