#!/usr/bin/env python
from functools import lru_cache
from math import isqrt

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data





def solve_part1(data, offset=0):
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1]) + offset
    lenght = int(data[2].split(": ")[1])
    print(f"{seed=} {start=} {lenght=}")
    
    array = list(seed)
    step = 0
    while len(array) <= start+lenght:
        wanted = array[step:2*step+1]
        for item in reversed(wanted):
            array.append(item)
        step += 1
        print(f"{step=}")

    return ''.join(array[start-1:start+lenght-1])
    pass

class IndexFinder:
    def __init__(self, seed):
        self.seed = seed
        self.delta = len(seed)

    @staticmethod
    def compute_length(step):
        return step * (step + 1) // 2

    def __getitem__(self, step):
        return self.compute_length(step) + self.delta

    def find(self, index):
        m = index - self.delta + 1
        # On résound compute_length
        n = (isqrt(8 * m + 1) - 1) // 2 
        if self.compute_length(n) < m:
            n += 1
        return n, self[n - 1], self[n]

    def get_value_at(self, index):
        print(f"Get {index=}")
        while index >= self.delta:
            step, start, _ = self.find(index)
            print(f"update index= {step} + {index} - {start} = {step+index-start}")
            # on copier step lettre 
            # au step n -> on a ajoute n lettre au step n-1 : donc n+n-1-1 -> dernière lettre posé
            # on retire le delta inversé (on reviens à reculons)
            delta_index = index - start
            index = step - 1 + step - 1 - delta_index
        return self.seed[index]



def solve_part2(data):
    seed = data[0].split(": ")[1]
    start = int(data[1].split(": ")[1]) + 100000000000000
    #start = int(data[1].split(": ")[1])
    lenght = int(data[2].split(": ")[1])
    print(f"{seed=} {start=} {lenght=}")

    finder = IndexFinder(seed)

    result = ""
    for index in range(start-1, start+lenght-1):
        r = finder.get_value_at(index)
        result += r
    return result
    print(f"{test=}")
    exit(0)

    mapping = {}
    result = 0
    step = 1
    while result < min_length_we_want:
        result = compute_length(step, len(seed))
        if step % 100000 == 0:
            print(f"{step=} {result=}")
        mapping[step] = result
        step += 1
    print(f"{step=}")
    exit(0)


    pass

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == "dceacbed"


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')
    assert result == "swnsfqwnmbfqwrwn"


def test_part2():
    data = load_test_data()
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == "edebcaac"


def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
