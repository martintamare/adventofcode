#!/usr/bin/env python

import sys
sys.path.append("../../")
from utils import Grid, Cell

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data

class CustomCell(Cell):
    @property
    def is_crystal(self):
        return self.data == "#"

    @property
    def is_robot(self):
        return self.data == "@"

    @property
    def is_shelter(self):
        return self.data == "S"

    @property
    def is_path(self):
        return self.data == "."

    @property
    def path_neighbors(self):
        return list(filter(lambda x: x.is_path or x.is_shelter, self.neighbors()))

    def cost_to_neighbor(self, neighbor, path):
        return 1

class SmallRegion(Grid):
    @property
    def start(self):
        for cell in self.cells:
            if cell.is_robot:
                return cell
        raise Exception("No start ?")

    @property
    def end(self):
        for cell in self.cells:
            if cell.is_shelter:
                return cell
        raise Exception("No end?")

    @property
    def shelter_moves(self):
        self.compute_best_path(self.start, self.end)
        if self.best_path is None:
            raise Exception("No best path")
        else:
            return self.best_path_cost

class Region(Grid):
    def __init__(self, data, cell_obj):
        super().__init__(data, cell_obj=cell_obj)
        self.small_regions = []
        self.make_small_regions()

    @property
    def shelter_moves(self):
        for r in self.small_regions:
            print(r)
            print(f"{r.shelter_moves}")
        return sum(map(lambda x: x.shelter_moves, self.small_regions))

    def make_small_regions(self):
        start = None
        end = None
        for col in range(self.cols):
            is_all_wall = True
            for row in range(self.rows):
                if not self.get_cell(row, col).is_crystal:
                    is_all_wall = False
            if is_all_wall:
                if start is None:
                    start = col
                elif end is None:
                    end = col
                    small_region_data = []
                    for row in range(self.rows):
                        r = []
                        for col in range(start, end+1):
                            r.append(self.data[row][col].data)
                        small_region_data.append(r)
                    small_region = SmallRegion(small_region_data, cell_obj=CustomCell)
                    self.small_regions.append(small_region)
                    start = end
                    end = None
                    



def solve_part1(data):
    regions = []

    r = []
    for l in data:
        if l:
            r.append(l)
        else:
            regions.append(r)
            r = []
    regions.append(r)

    result = 1
    for r in regions:
        region = Region(r, cell_obj=CustomCell)
        print(region)
        shelter_moves = region.shelter_moves
        result *= shelter_moves
        print(f"{shelter_moves=}")
        input()
    return result


def solve_part2(data):
    pass

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 48384


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_test_data()
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == 25


def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
#test_part2()
#part2()
