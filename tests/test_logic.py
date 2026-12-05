from problems.logic import (
    binary_search,
    character_frequency,
    frequency_counter,
    is_palindrome,
    linear_search,
    merge_dictionaries,
    remove_duplicates,
    reverse_string,
    second_largest,
    two_sum,
)


def test_reverse_string():
    assert reverse_string("python") == "nohtyp"
    assert reverse_string("") == ""


def test_is_palindrome_ignores_case_and_non_alphanumeric_characters():
    assert is_palindrome("Level")
    assert is_palindrome("A man, a plan, a canal: Panama!")
    assert is_palindrome("")
    assert not is_palindrome("work order")


def test_character_frequency_counts_spaces():
    assert character_frequency("hello world") == {
        "h": 1,
        "e": 1,
        "l": 3,
        "o": 2,
        " ": 1,
        "w": 1,
        "r": 1,
        "d": 1,
    }
    assert character_frequency("") == {}


def test_remove_duplicates_preserves_order_and_handles_unhashable_items():
    assert remove_duplicates([1, 2, 2, 3, 1]) == [1, 2, 3]
    assert remove_duplicates([[1], [1], [2]]) == [[1], [2]]
    assert remove_duplicates([]) == []


def test_second_largest_is_distinct_without_sorting():
    assert second_largest([10, 5, 8, 10, 7]) == 8
    assert second_largest([4, 4, 4]) is None
    assert second_largest([1]) is None
    assert second_largest([]) is None


def test_frequency_counter():
    assert frequency_counter(["open", "closed", "open"]) == {
        "open": 2,
        "closed": 1,
    }
    assert frequency_counter([]) == {}


def test_merge_dictionaries_uses_second_dictionary_on_conflicts():
    first = {"shared": 1, "first": 2}
    second = {"shared": 3, "second": 4}
    assert merge_dictionaries(first, second) == {
        "shared": 3,
        "first": 2,
        "second": 4,
    }
    assert first == {"shared": 1, "first": 2}


def test_linear_search_returns_first_match_or_negative_one():
    assert linear_search([4, 8, 8, 12], 8) == 1
    assert linear_search([4, 8, 12], 7) == -1
    assert linear_search([], 1) == -1


def test_binary_search_returns_first_match_or_negative_one():
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 3, 3, 9], 3) == 1
    assert binary_search([1, 3, 5], 2) == -1
    assert binary_search([], 1) == -1


def test_two_sum_returns_distinct_indices_or_none():
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([3, 3], 6) == (0, 1)
    assert two_sum([3], 6) is None
    assert two_sum([], 0) is None
