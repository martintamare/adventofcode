#!/usr/bin/env python
from collections import Counter
import math

test_data = [
57,
57,
55,
57,
76,
78,
57,
45,
43,
78,
43,
76,
43,
78,
57,
45,
57,
76,
43,
43,
76,
]


def load_data():
    data = []
    with open('input.txt', 'r') as f:
        for r in f.readlines():
            data.append(int(r.strip()))
    return data


def solve_part1(data):
    cnt = Counter(data)
    keys = list(map(lambda x: x[0], cnt.most_common(3)))
    return math.prod(keys)


def solve_part2(data):
    cnt = Counter(data)
    keys = list(map(lambda x: x[0], cnt.most_common()[:-4:-1]))
    return math.prod(keys)


def test_part1():
    data = test_data
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 186276


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = test_data
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == 193050


def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
