def most_frequent(numbers):
    if not numbers:
        return None

    frequency = {}

    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    most_common = None
    highest_count = 0

    for num, count in frequency.items():
        if count > highest_count:
            highest_count = count
            most_common = num

    return most_common


print(most_frequent([2, 5, 2, 8, 2, 5]))
print(most_frequent([4, 7, 7, 4]))
print(most_frequent([]))
