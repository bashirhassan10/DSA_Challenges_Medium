def closest_number(numbers, target):
    closest = numbers[0]

    for number in numbers:
        if abs(number - target) < abs(closest - target) or (abs(number - target) == abs(closest - target) and number < closest):
            closest = number

    return closest


numbers = [4, 8, 15, 20]
target = 13

print(closest_number(numbers, target))
