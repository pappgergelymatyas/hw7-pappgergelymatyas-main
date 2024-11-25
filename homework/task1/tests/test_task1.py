from homework.task1.task1 import task1


class TestTask1:
    def test_single_word_with_a(self):
        assert task1(["apple"]) == 0  # Single word with 'a'

    def test_multiple_words(self):
        assert task1(["a", "aA", "abc"]) == 1  # 'aA' has 2 'a's

    def test_case_insensitivity(self):
        assert task1(["Aaa", "banana", "cat"]) == 0  # 'Aaa' has 3 'a's

    def test_no_a_in_words(self):
        assert task1(["hello", "world", "test"]) == -1  # No 'a's present

    def test_tie_for_maximum_a(self):
        assert task1(["array", "Alaska", "data"]) == 1  # 'Alaska' has 3 'a's

    def test_empty_list(self):
        assert task1([]) == -1  # No words in the list

    def test_word_with_most_a_at_the_end(self):
        assert (
            task1(["hello", "Aardvark", "banana"]) == 1
        )  # 'Aardvark' and 'banana' both have 3 'a's, choose the first

    def test_all_words_with_same_number_of_a(self):
        assert task1(["cat", "bat", "rat"]) == 0  # All have 1 'a', return the first

    def test_word_with_only_a(self):
        assert task1(["a", "aaa", "aa"]) == 1  # 'aaa' has the most 'a's
