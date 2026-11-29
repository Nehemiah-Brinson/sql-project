def levenshtein_distance(first: str, second: str) -> int:
    if first == second:
        return 0

    if len(first) < len(second):
        first, second = second, first

    previous_row = list(range(len(second) + 1))
    for first_index, first_char in enumerate(first, start=1):
        current_row = [first_index]
        for second_index, second_char in enumerate(second, start=1):
            current_row.append(min(
                current_row[-1] + 1,
                previous_row[second_index] + 1,
                previous_row[second_index - 1] + (first_char != second_char),
            ))
        previous_row = current_row

    return previous_row[-1]
