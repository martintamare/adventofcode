#!/usr/bin/env python
from functools import cached_property

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


class Location:
    def __init__(self, index, raw, hashmap):
        self.index = index
        self.raw = raw
        self.hashmap = hashmap


    def __repr__(self):
        return self.raw

    @property
    def coordinates(self):
        return self.x, self.y

    @property
    def type(self):
        if self.raw.startswith(self.index):
            if "is at" in self.raw:
                return 0
            elif " from " in self.raw:
                return 1
            elif " between " in self.raw:
                return 2
            else:
                print("XBAXAAX")
                raise
        else:
            if " from " in self.raw:
                return 3
            else:
                print("WHAT IS THIS MESS")
                

    @cached_property
    def relative_to_index(self):
        if not self.type == 1:
            raise
        return self.raw.split("from ")[-1]

    @property
    def relative_to(self):
        if self.relative_to_index not in self.hashmap:
            raise Exception(f"{self.relative_to_index} not in hashmap")
        return self.hashmap[self.relative_to_index]

    @cached_property
    def x_delta(self):
        if not self.type == 1:
            raise
        return int(self.raw.split(" from ")[0].split(" is ")[-1].split(',')[0])

    @cached_property
    def y_delta(self):
        if not self.type == 1:
            raise
        return int(self.raw.split(" from ")[0].split(" is ")[-1].split(',')[1])

    @cached_property
    def between_source_a(self):
        if not self.type == 2:
            raise
        return self.raw.split("is between ")[1].split(" and ")[0]

    @cached_property
    def between_source_b(self):
        if not self.type == 2:
            raise
        return self.raw.split("is between ")[1].split(" and ")[1]


    @cached_property
    def x(self):
        if self.type == 0:
            return int(self.raw.split(" is at ")[1].split(',')[0])
        elif self.type == 1:
            print(f"{self.index} {self.raw=}")
            return self.relative_to.x + self.x_delta
        elif self.type == 2:
            return int((self.hashmap[self.between_source_a].x + self.hashmap[self.between_source_b].x)/2)


    @cached_property
    def y(self):
        if self.type == 0:
            return int(self.raw.split(" is at ")[1].split(',')[1])
        elif self.type == 1:
            return self.relative_to.y + self.y_delta
        elif self.type == 2:
            return int((self.hashmap[self.between_source_a].y + self.hashmap[self.between_source_b].y)/2)



def solve(data, wanted="SHOVEL"):
    hashmap = {}
    for line in data:
        index = line.split(' ')[0]
        location = Location(index, line, hashmap)
        hashmap[index] = location

    to_add = []

    while True:
        new_location = None
        for location in hashmap.values():
            if location.type == 1:
                if location.relative_to_index not in hashmap:
                    new_location = Location(location.relative_to_index, location.raw, hashmap)
                    print(f"Adding {new_location=}")
                    break
        if new_location:
            hashmap[new_location.index] = new_location
            new_location = None
        else:
            break

    #for index, location in hashmap.items():
    #    print(f"{index=} {location.coordinates=}")
    print(f"{hashmap['GVT'].coordinates=}")
    print(f"{hashmap[wanted]=}")
    return f"{hashmap[wanted].x},{hashmap[wanted].y}"


def solve_part2(data):
    pass

def test_part1():
    data = load_test_data()
    result = solve(data)
    print(f'test1 is {result}')
    assert result == "10185,13797"


def part1():
    data = load_data()
    result = solve(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_test_data()
    result = solve(data)
    print(f'test2 is {result}')
    assert result == "10185,13797"


def part2():
    data = load_data()
    result = solve(data, wanted="GVT")
    print(f'part2 is {result}')


#test_part1()
#part1()
part2()
