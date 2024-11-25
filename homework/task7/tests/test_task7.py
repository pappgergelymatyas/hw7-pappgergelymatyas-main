from homework.task7.task7 import task7


class TestTask7:
    def test_basic_case(self):
        assert task7(["abfg", "Bcd", "Ijk"], "b") == 2  # "abfg" and "Bcd" contain "b"

    def test_case_insensitivity(self):
        assert (
            task7(["Hello", "world", "Beautiful"], "b") == 1
        )  # "Beautiful" "b" (case-insensitive)

    def test_no_occurrences(self):
        assert task7(["apple", "orange", "grape"], "z") == 0  # None contain "z"

    def test_empty_list(self):
        assert task7([], "e") == 0  # An empty list should return 0

    def test_letter_at_different_positions(self):
        assert (
            task7(["ball", "basket", "bat", "table"], "b") == 4
        )  # All words contain "b"

    def test_single_letter_strings(self):
        assert task7(["a", "b", "c", "d"], "b") == 1  # Only "b" contains the letter

    def test_large_list(self):
        assert (
            task7(["apple"] * 1000 + ["banana"], "a") == 1001
        )  # Test with large input size

    def test_letter_not_present(self):
        assert (
            task7(["xyz", "mnop", "qrst"], "a") == 0
        )  # "a" is not present in any string

    def test_all_strings_contain_letter(self):
        assert task7(["aaaa", "bbaa", "ab", "a"], "a") == 4  # All strings contain "a"
