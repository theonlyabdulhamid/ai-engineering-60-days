numbers = [3, 4, 6, 8]
target = 10


# time complexity O(n^2)
def solution1(numbers, target):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] + numbers[j] == target:
                return (numbers[i], numbers[j])
    return None


def solution2(numbers, target):
    visited = {}

    for i, number in enumerate(numbers):
        neeeded = target - number

        if neeeded in visited:
            return (visited[neeeded], i)

        visited[number] = i

    return None


# Given a list of numbers, determine whether any number appears more than once.
def has_duplicates(numbers):
    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            if numbers[i] == numbers[j]:
                return True
    return False


# second solution using set
def has_duplicates_set(numbers):
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)
    return False
