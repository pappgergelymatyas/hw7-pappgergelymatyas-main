from homework.task6.task6 import task6


class TestTask6:
    def test_basic_case(self):
        assert task6(["aBab", "ccaakjiHzuitg", "cacCrg", "hhhj", "aBGKi"]) == "caccrg"
        # 'caccrg' is the longest with a letter appearing 3 times

    def test_no_word_with_three_same_letters(self):
        assert task6(["hello", "world", "test"]) == ""
        # No words have the same letter appearing 3 times

    def test_all_words_with_three_same_letters(self):
        assert task6(["aaa", "bbb", "ccc"]) == "aaa"
        # All words qualify, return the first one

    def test_mixed_case_letters(self):
        assert task6(["AaA", "bbb", "CcC"]) == "aaa"
        # Upper and lower case should be treated the same

    def test_empty_list(self):
        assert task6([]) == ""
        # An empty list should return an empty string

    def test_large_input(self):
        assert task6(["a" * 1000, "bbba", "ccc", "dddd"]) == "a" * 1000
        # Test with very large input to ensure function handles it

    def test_tie_same_length_words(self):
        assert task6(["abcdeee", "abcdfff", "abccccc"]) == "abcdeee"
        # Multiple words with the same length, return the first one

    def test_word_with_repeated_letters_at_the_end(self):
        assert task6(["dog", "cat", "mississippi"]) == "mississippi"
        # 'mississippi' has 'i' appearing 4 times

    def test_single_word_list(self):
        assert task6(["aaaaa"]) == "aaaaa"
        # Single word should be checked if it meets the criteria
