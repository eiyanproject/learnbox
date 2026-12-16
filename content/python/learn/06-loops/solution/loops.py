def sum_to(n):
    # The accumulator starts before the loop, so it is set to 0 once.
    total = 0
    for i in range(1, n + 1):  # n + 1: the stop value is not included
        total += i
    return total


def fizzbuzz(n):
    result = []
    for i in range(1, n + 1):
        # 15 first: a multiple of 15 is also a multiple of 3 and of 5.
        if i % 15 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result


def collatz_steps(n):
    # while, not for: the number of steps is not known in advance.
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


def first_repeated(words):
    seen = []
    for word in words:
        if word in seen:
            return word  # the first repeat ends the search at once
        seen.append(word)
    return None  # only reached when the loop finished without a repeat
