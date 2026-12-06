#!/usr/bin/env python
import math

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


def print_grid(grid):
    for row in grid:
        print(row)

class Light:
    def __init__(self, value):
        self.value = value
        self.links = set()
        self.row = None
        self.col = None
        self.grid = None

    @property
    def placed(self):
        if self.row is not None and self.col is not None:
            return True
        else:
            return False

    @property
    def grid_size(self):
        return len(self.grid)

    @property
    def grid_middle(self):
        return int(len(self.grid) - 1 / 2)

    @property
    def position(self):
        return self.row, self.col

    def position_with(self, rotation, flip):
        return self.row_with(rotation, flip), self.col_with(rotation, flip)

    def row_with(self, rotation, flip):
        row = self.row
        if rotation == 0:
            pass
        elif rotation == 1:
            row = self.col
        elif rotation == 2:
            row = self.grid_size - 1 - self.row
        elif rotation == 3:
            row = self.grid_size - 1 - self.col

        if flip == 0:
            pass
        elif flip == 1:
            pass
        elif flip == 2:
            diff_row = row - self.grid_middle
            row = row - 2 * diff_row
        elif flip == 3:
            diff_row = row - self.grid_middle
            row = row - 2 * diff_row

        return row

    def col_with(self, rotation, flip):
        col = self.col
        if rotation == 0:
            pass
        elif rotation == 1:
            col = self.grid_size - 1 - self.row
        elif rotation == 2:
            diff_col = col - self.grid_middle
            col = col - 2 * diff_col
        elif rotation == 3:
            col = self.row

        if flip == 0:
            pass
        elif flip == 1:
            diff_col = col - self.grid_middle
            col = col - 2 * diff_col
        elif flip == 2:
            pass
        elif flip == 3:
            diff_col = col - self.grid_middle
            col = col - 2 * diff_col

        return col

    def add_link_to(self, other_light):
        self.links.add(other_light)
        other_light.links.add(self)

    def __eq__(self, other):
        return isinstance(other, Light) and self.value == other.value

    def __hash__(self):
        return hash(self.value)

    def __repr__(self):
        return f"{self.value}"


def solve_part1(data, part=1, wanted_id=None, offsets=[]):
    lights = set()
    hashmap = {}

    for line in data:
        splitted = line.split('-')
        value = int(splitted[0])
        links = list(map(int, splitted[1].split(',')))
        if value not in hashmap:
            root_light = Light(value)
            hashmap[value] = root_light
        else:
            root_light = hashmap[value]

        lights.add(root_light)

        for link in links:
            if link not in hashmap:
                light = Light(link)
                hashmap[link] = light
            else:
                light = hashmap[link]

            lights.add(light)
            light.add_link_to(root_light)
    print(f"{len(lights)=}")
    square_size = int(math.sqrt(len(lights)))
    assert square_size * square_size == len(lights)

    grid = []
    for row in range(square_size):
        line = []
        for col in range(square_size):
            line.append(None)
        grid.append(line)
    print(grid)

    # On cherche un coin : links = 2
    corners = list(filter(lambda x: len(x.links) == 2, lights))
    print(f"{corners=}")
    assert len(corners) == 4

    # Premier corner : 0:0
    first_corner = corners.pop(0)
    first_corner.row = 0
    first_corner.col = 0
    first_corner.grid = grid
    grid[0][0] = first_corner

    # first line ?
    current = first_corner
    
    row = 0
    col = 0
    direction = "right"
    current = first_corner

    for row in range(square_size):
        for col in range(square_size):
            if row == 0 and col == 0:
                continue
            if row == 0 or row == square_size - 1:
                if col == 0 or col == square_size - 1:
                    wanted_links = 2
                else:
                    wanted_links = 3
            elif col == 0 or col == square_size - 1:
                wanted_links = 3
            else:
                wanted_links = 4

            neighbors = []
            if col > 0:
                if grid[row][col - 1]:
                    neighbors.append(grid[row][col - 1])
            if row > 0:
                if grid[row - 1][col]:
                    neighbors.append(grid[row - 1][col])


            print(f"({row},{col}) {neighbors=} {wanted_links=}")
            next_lights = list(filter(
                lambda x:
                    not x.placed and
                    all(light in x.links for light in neighbors) and
                    len(x.links) == wanted_links,
                lights))
            print(f"{next_lights=}")
            if next_lights:
                next_light = next_lights[0]
                grid[row][col] = next_light
                next_light.row = row
                next_light.col = col
                next_light.grid = grid
                current = next_light
            else:
                print("WHAT TO DO")
                input()

            print_grid(grid)

    if part == 1:
        mid_index = int((square_size - 1) / 2)
        return grid[mid_index][mid_index].value
    else:

        for rotation in [0, 1, 2, 3]:
            for flip in [0, 1, 2, 3]:
                light1_offset = list(map(int, offsets[0].split(',')))
                light2_offset = list(map(int, offsets[1].split(',')))
                light3_offset = list(map(int, offsets[2].split(',')))

                print(f"Light 1 : {hashmap[1].position_with(rotation, flip)} {light1_offset=}")
                print(f"Light 2 : {hashmap[2].position_with(rotation, flip)} {light2_offset=}")
                print(f"Light 3 : {hashmap[3].position_with(rotation, flip)} {light3_offset=}")

                l1_row = hashmap[1].row_with(rotation, flip) - light1_offset[0]
                l2_row = hashmap[2].row_with(rotation, flip) - light2_offset[0]
                l3_row = hashmap[3].row_with(rotation, flip) - light3_offset[0]

                l1_col = hashmap[1].col_with(rotation, flip) - light1_offset[1]
                l2_col = hashmap[2].col_with(rotation, flip) - light2_offset[1]
                l3_col = hashmap[3].col_with(rotation, flip) - light3_offset[1]

                row_ok = False
                col_ok = False
                if l1_row == l2_row and l2_row == l3_row:
                    row_ok = True
                if l1_col == l2_col and l2_col == l3_col:
                    col_ok = True

                if row_ok and col_ok:
                    light = hashmap[wanted_id]
                    print(f"OKKKKKKKKKKKKKKKKKKKKKKk {light.position_with(rotation, flip)} {l1_row} {l1_col}")
                    row = light.row_with(rotation, flip) - l1_row
                    col = light.col_with(rotation, flip) - l1_col
                    return f"{row},{col}"
                else:
                    continue








def solve_part2(data):
    pass

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 6


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_test_data()
    result = solve_part1(data, part=2, wanted_id=7, offsets=["11,20", "10,22", "12,20"])
    print(f'test2 is {result}')
    assert result == "12,22"


def part2():
    data = load_data()
    result = solve_part1(data, part=2, wanted_id=2026, offsets=["47,30", "29,59", "56,35"])
    print(f'part2 is {result}')


#test_part1()
#part1()
test_part2()
part2()
