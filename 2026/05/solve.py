#!/usr/bin/env python
from itertools import *
from math import floor

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


class Operator:
    def __init__(self, raw):
        self.raw = raw

    def __repr__(self):
        return self.raw

    @property
    def is_int(self):
        try:
            int(self.raw)
            return True
        except ValueError:
            return False

    @property
    def is_mul(self):
        return self.raw[0] == "*"

    @property
    def is_div(self):
        return self.raw[0] == "/"

    @property
    def is_oct(self):
        return self.raw == "oct"

    @property
    def is_bksp(self):
        return self.raw == "bksp"

    @property
    def is_ab(self):
        return "->" in self.raw

    @property
    def type(self):
        if self.is_int:
            return "int"
        elif self.is_mul:
            return "*"
        elif self.is_div:
            return "/"

    @property
    def value(self):
        if self.is_int:
            return int(self.raw)
        elif self.is_div or self.is_mul:
            return int(self.raw[1:])
        else:
            raise Exception("TODO")

    @property
    def a(self):
        if self.is_ab:
            return self.raw.split("->")[0]
        else:
            raise Exception("a for ab only")

    @property
    def b(self):
        if self.is_ab:
            return self.raw.split("->")[1]
        else:
            raise Exception("b for ab only")

    def next(self, current):
        #print(f"{current=} pushing {self}")
        if self.is_int:
            return current*10+self.value
        elif self.is_mul:
            return current * self.value
        elif self.is_div:
            return floor(current / self.value)
        elif self.is_oct:
            return int(f"{oct(current)}"[2:])
        elif self.is_bksp:
            if current < 10:
                return 0
            else:
                return int(f"{current}"[0:-1])
        elif self.is_ab:
            temp = f"{current}"
            return int(temp.replace(self.a, self.b))

    def next2(self, current):
        #print(f"{current=} pushing {self}")
        if self.is_int:
            result = current*10+self.value
        elif self.is_mul:
            result = current * self.value
        elif self.is_div:
            result = floor(current / self.value)
        elif self.is_oct:
            result = int(f"{oct(current)}"[2:])
        elif self.is_bksp:
            if current < 10:
                result = 0
            else:
                result = int(f"{current}"[0:-1])
        elif self.is_ab:
            temp = f"{current}"
            result = int(temp.replace(self.a, self.b))
        if result > 9999:
            return current
        else:
            return result

def solve_part2(data):
    raw = data[0]
    operators = raw.split(' ')
    operators = list(map(lambda x: Operator(x[1:-1]), operators))

    results = set()

    for operator in operators:
        result = 0
        results.add(operator.next2(result))

    iteration = 1
    while True:
        print(f"{iteration=} {len(results)=}")
        new_results = set()
        added = 0
        for operator in operators:
            for result in results:
                new = operator.next2(result)
                new_results.add(new)
                if new not in results:
                    added += 1
        if not added:
            break
        else:
            results = new_results
            iteration += 1

    print(results)
    added = 0

    return sum(results)

def solve_part1(data):
    raw = data[0]
    operators = raw.split(' ')
    operators = list(map(lambda x: Operator(x[1:-1]), operators))

    results = set()
    for buttons_to_push in range(0, 4):
        print(f"{buttons_to_push=}")
        for ops in product(operators, repeat=buttons_to_push):
            print(f"buttons {ops}")
            result = 0
            for op in ops:
                now= op.next(result)
                print(f"{result=} now={now}")
                result = now
            print(f"final {result=}")
            results.add(result)
    print(sorted(results))
    return sum(results)

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 4268


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_test_data()
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == 35332647


def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
