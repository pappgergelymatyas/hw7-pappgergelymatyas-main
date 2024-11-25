from homework.task4.task4 import task4


class TestTask4:
    def test_basic_case(self):
        assert task4(["bAbB", "cad", "BBaaCc"], "B") == "bAbB"  # 'bAbB' has 3 'B's

    def test_case_insensitivity(self):
        assert task4(["hello", "HELLO", "HeLlo"], "l") == "hello"  # 'HELLO' has 2 'L's

    def test_no_occurrence(self):
        assert task4(["apple", "orange", "banana"], "z") == ""  # No string contains 'z'

    def test_multiple_strings_with_same_count(self):
        assert task4(["apple", "grape", "banana"], "a") == "banana"  # banana have 3 'a'

    def test_empty_list(self):
        assert task4([], "e") == ""  # Empty list should return an empty string

    def test_letter_not_in_any_string(self):
        assert (
            task4(["dog", "cat", "fish"], "x") == ""
        )  # 'x' is not present in any string

    def test_single_word_list(self):
        assert task4(["Balloons"], "o") == "Balloons"  # 'Balloons' has 2 'o's

    def test_large_list(self):
        assert (
            task4(["apple"] * 1000 + ["banana"], "a") == "banana"
        )  # Test with large input

    def test_word_with_highest_count_at_end(self):
        assert task4(["cat", "dog", "aaa"], "a") == "aaa"  # 'aaa' has the most 'a's

    def test_mixed_case_letter(self):
        assert (
            task4(["AAa", "aaA", "aAa"], "A") == "AAa"
        )  # All have 3 'A's, return the first
