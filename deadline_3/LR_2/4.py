def my_range(start, end, step):
    if step == 0:
        raise ValueError(" шаг не может быть 0")

    current = start
    if step > 0:
        while current < end:
            yield current
            current += step
    else:
        while current > end:
            yield current
            current += step


if __name__ == "__main__":
    for i in my_range(1, 3, 0.5):
        print(i)
