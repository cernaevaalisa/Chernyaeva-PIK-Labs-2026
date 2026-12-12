import random


def gen_random(num_count, begin, end):
    first = begin if begin % 2 == 0 else begin + 1
    last = end if end % 2 == 0 else end - 1

    if first > last:
        raise ValueError("В заданном диапазоне нет чётных чисел")

    for _ in range(num_count):
        yield random.randrange(first, last + 1, 2)


if __name__ == '__main__':
    print(list(gen_random(5, 1, 3)))
    print(list(gen_random(7, 2, 10)))
