def reverse_string(text):
    return text[::-1]


def is_palindrome(text):
    normalized = "".join(
        character.casefold()
        for character in text
        if character.isalnum()
    )
    return normalized == normalized[::-1]


def character_frequency(text):
    counts = {}
    for character in text:
        counts[character] = counts.get(character, 0) + 1
    return counts


def remove_duplicates(items):
    unique_items = []
    for item in items:
        if item not in unique_items:
            unique_items.append(item)
    return unique_items


def second_largest(numbers):
    largest = None
    second = None

    for number in numbers:
        if largest is None or number > largest:
            if largest != number:
                second = largest
                largest = number
        elif number != largest and (second is None or number > second):
            second = number

    return second


def frequency_counter(items):
    counts = {}
    for item in items:
        counts[item] = counts.get(item, 0) + 1
    return counts


def merge_dictionaries(first, second):
    merged = first.copy()
    merged.update(second)
    return merged


def linear_search(items, target):
    for index, item in enumerate(items):
        if item == target:
            return index
    return -1


def binary_search(sorted_items, target):
    low = 0
    high = len(sorted_items) - 1
    found_index = -1

    while low <= high:
        middle = (low + high) // 2
        if sorted_items[middle] < target:
            low = middle + 1
        elif sorted_items[middle] > target:
            high = middle - 1
        else:
            found_index = middle
            high = middle - 1

    return found_index


def two_sum(numbers, target):
    seen = {}

    for index, number in enumerate(numbers):
        complement = target - number
        if complement in seen:
            return seen[complement], index
        if number not in seen:
            seen[number] = index

    return None
