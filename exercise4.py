from collections import deque

def reverse_first(queue, k):
    queue = deque(queue)
    stack = []

    for _ in range(k):
        stack.append(queue.popleft())

    while stack:
        queue.append(stack.pop())

    for _ in range(len(queue) - k):
        queue.append(queue.popleft())

    return list(queue)


print(reverse_first([10, 20, 30, 40, 50], 3))
print(reverse_first([30, 20, 10, 40, 50], 2))
print(reverse_first([1, 2, 3, 4], 2))
