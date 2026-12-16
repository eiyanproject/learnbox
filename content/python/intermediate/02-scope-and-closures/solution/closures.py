def make_counter(start=0):
    count = start  # each make_counter call gets its own count

    def increment():
        nonlocal count  # count += 1 reassigns, so it needs nonlocal
        count += 1
        return count

    return increment  # the function itself, not increment()


def make_multiplier(n):
    # The lambda reads n when it is called; n never changes, so that is fine.
    return lambda x: x * n


def make_accumulator():
    values = []

    def add(x):
        values.append(x)  # changes the list, never reassigns values: no nonlocal
        return sum(values) / len(values)

    return add


def make_adders(n):
    # i=i copies the current i into each lambda's default, so each one
    # keeps its own value instead of the loop's last one.
    return [lambda x, i=i: x + i for i in range(n)]
