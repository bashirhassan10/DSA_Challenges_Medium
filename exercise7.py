def first_position(numbers, target):
    left = 0
    right = len(numbers) - 1
    answer = -1

    while left <= right:
        mid = (left + right) 

        if numbers[mid] == target:
            answer = mid
            right = mid - 1

        elif numbers[mid] < target:
            left = mid + 1

        else:
            right = mid - 1

    return answer


print(first_position([2, 4, 4, 4, 8, 10], 4))
print(first_position([1, 3, 5, 7], 6))
