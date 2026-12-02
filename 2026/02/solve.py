#!/usr/bin/env python
from itertools import cycle
from functools import lru_cache
from collections import Counter

test_data = {
    "obbvb": 16,
    "roygbv": 11,
    "vbgyor": 30,
    "vvvvvv": 35,
}

test_data_2 = {
    "rybryb": 32,
    "vrvbvg": 33,
    "groovyyoyo": 55,
    "roygbvroygbvroygbv": 103,
}



@lru_cache
def distance_to(from_color, to_color):
    waypoints = cycle("roygbv")
    current = next(waypoints)
    while from_color != current:
        current = next(waypoints)
    distance = 1
    current = next(waypoints)
    while to_color != current:
        current = next(waypoints)
        distance += 1
    return distance
    


def load_data():
    data = []
    with open('input.txt', 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


def solve_part1(data):
    waypoints = cycle("roygbv")
    current = next(waypoints)
    distance = 0
    for wanted in data:
        to_test = next(waypoints)
        distance += distance_to(current, wanted)
        current = wanted
    return distance

@lru_cache
def get_next_position(start_position):
    positions = "roygbv"
    current_index = positions.index(start_position)
    #print(f"{start_position} is at index {current_index}")
    next_index = (current_index + 5) % 6
    #print(f"{next_index=} which is {positions[next_index]}")
    return positions[next_index]


def solve_part2(data):
    counter = Counter(data)
    # Init je suis à r
    # r first
    # si pas r -> v
    
    # Si pas init : current
    # current first
    # si pas current first current + 6 -1 ?
    
    print(counter)
    sorted_data = ''
    start_position = "r"
    while len(sorted_data) != len(data):
        if start_position in counter:
            #print(counter[start_position])
            for i in range(counter[start_position]):
                sorted_data += start_position
            del counter[start_position]
            #print(f"{sorted_data=}")
        else:
            start_position = get_next_position(start_position)
    return sorted_data


def test_part1():
    for data, wanted_result in test_data.items():
        result = solve_part1(data)
        print(f'Result for {data=} is {result}')
        assert result == wanted_result


def part1():
    data = load_data()
    result = solve_part1(data[0])
    print(f'part1 is {result}')


def test_part2():
    for data, wanted_result in test_data_2.items():
        sorted_data = solve_part2(data)
        print(f"{data=} {sorted_data=}")
        result = solve_part1(sorted_data)
        print(f'Result for {data=} is {result}')
        assert result == wanted_result


def part2():
    data = load_data()
    result = solve_part2(data[0])
    result = solve_part1(result)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
