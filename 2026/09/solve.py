#!/usr/bin/env python
from itertools import combinations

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

all_combinations = sorted(list(map(lambda x: ''.join(sorted(x)), list(combinations("F7JL|-", 2)))))
# ['-7', '-F', '-J', '-L', '-|', '7F', '7J', '7L', '7|', 'FJ', 'FL', 'F|', 'JL', 'J|', 'L|']

mapping = {
    '-7': "",
    '-F': "",
    '-J': "",
    '-L': "",
    '-|': "",
    '7F': "",
    '7J': "",
    '7L': "",
    '7|': "",
    'FJ': "",
    'FL': "",
    'F|': "",
    'JL': "",
    'J|': "",
    'L|': "",
}


print(all_combinations)

class CustomCell(Cell):
    @property
    def is_obstruction(self):
        return self.data == "#"

    @property
    def is_damaged(self):
        return self.data == "."

    @property
    def is_vertical(self):
        return self.data == "|"

    @property
    def is_horizontal(self):
        return self.data == "-"

    @property
    def is_corner(self):
        return self.data in ["F", "7", "L", "J"]

    @property
    def factor(self):
        return 1 + self.row + 1000 * self.col

    def can_connect_right(self, damaged=True):
        if not self.right_cell:
            return False
        if damaged and self.right_cell.is_damaged:
            return True
        elif self.right_cell.data in ["-", "7", "J"]:
            return True
        else:
            return False

    def can_connect_left(self, damaged=True):
        if not self.left_cell:
            return False
        if damaged and self.left_cell.is_damaged:
            return True
        elif self.left_cell.data in ["-", "F", "L"]:
            return True
        else:
            return False

    def can_connect_up(self, damaged=True):
        if not self.up_cell:
            return False
        if damaged and self.up_cell.is_damaged:
            return True
        elif self.up_cell.data in ["|", "F", "7"]:
            return True
        else:
            return False

    def can_connect_down(self, damaged=True):
        if not self.down_cell:
            return False
        if damaged and self.down_cell.is_damaged:
            return True
        elif self.down_cell.data in ["|", "J", "L"]:
            return True
        else:
            return False

    @property
    def time_to_print(self):
        if self.is_obstruction or self.is_damaged:
            return 0
        elif self.is_vertical:
            return 2
        elif self.is_horizontal:
            return 3
        elif self.data == "F":
            return 5
        elif self.data == "7":
            return 7
        elif self.data == "L":
            return 11
        elif self.data == "J":
            return 13




    def neighbors(self):
        neighbors = []
        vectors = []

        # Inline
        # Plus haut
        vector = (-1,0)
        cell = self.get_next(vector)
        if cell is not None:
            if cell.is_damaged or cell.is_vertical or cell.data in ["F","7"]:
                neighbors.append(cell)
            else:
                pass
        # Plus bas
        vector = (1,0)
        cell = self.get_next(vector)
        if cell is not None:
            if cell.is_damaged or cell.is_vertical or cell.data in ["L","J"]:
                neighbors.append(cell)
            else:
                pass
        # A droite
        vector = (0,1)
        cell = self.get_next(vector)
        if cell is not None:
            if cell.is_damaged or cell.is_horizontal or cell.data in ["7","J"]:
                neighbors.append(cell)
            else:
                pass
        # A gauche
        vector = (0,-1)
        cell = self.get_next(vector)
        if cell is not None:
            if cell.is_damaged or cell.is_horizontal or cell.data in ["F","L"]:
                neighbors.append(cell)
            else:
                pass

        return neighbors


    

class CustomGrid(Grid):
    @property
    def time_to_print(self):
        time = 0
        for cell in self.cells:
            time += cell.time_to_print * cell.factor
        return time

def solve_part1(data):
    grid = CustomGrid(data, cell_obj=CustomCell)

    while True:
        changes = 0
        for cell in grid.cells:
            if cell.is_damaged:
                new_data = None
                neighbors = list(filter(lambda x: not x.is_obstruction, cell.neighbors()))
                fixed_neighbors = list(filter(lambda x: not x.is_damaged, neighbors))
                if len(neighbors) == 2:
                    if cell.can_connect_left(damaged=True):
                        if cell.can_connect_right(damaged=True):
                            new_data = "-"
                        elif cell.can_connect_up(damaged=True):
                            new_data = "J"
                        elif cell.can_connect_down(damaged=True):
                            new_data = "7"
                    elif cell.can_connect_right(damaged=True):
                        if cell.can_connect_up(damaged=True):
                            new_data = "L"
                        elif cell.can_connect_down(damaged=True):
                            new_data = "F"
                    elif cell.can_connect_up(damaged=True):
                        if cell.can_connect_down(damaged=True):
                            new_data = "|"
                elif len(fixed_neighbors) == 2:
                    if cell.can_connect_left(damaged=False):
                        if cell.can_connect_right(damaged=False):
                            new_data = "-"
                        elif cell.can_connect_up(damaged=False):
                            new_data = "J"
                        elif cell.can_connect_down(damaged=False):
                            new_data = "7"
                    elif cell.can_connect_right(damaged=False):
                        if cell.can_connect_up(damaged=False):
                            new_data = "L"
                        elif cell.can_connect_down(damaged=False):
                            new_data = "F"
                    elif cell.can_connect_up(damaged=False):
                        if cell.can_connect_down(damaged=False):
                            new_data = "|"
                if new_data is not None:
                    cell.data = new_data
                    changes += 1
                        

                #neighbors = list(filter(lambda x: not x.is_obstruction, cell.neighbors()))
                #print(f"Looking at {cell=} {neighbors=}")
                #if cell.left_cell and cell.left_cell.data in ["-", "F", "L"]:
                #    # -
                #    if cell.right_cell and cell.right_cell.data in ["-", "7", "J"]:
                #        cell.data = "-"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    # J
                #    elif cell.up_cell and cell.up_cell.data in ["|", "7", "F"]:
                #        cell.data = "J"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    # 7
                #    elif cell.down_cell and cell.down_cell.data in ["|", "J", "L"]:
                #        cell.data = "7"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    elif not cell.right_cell:
                #        if not cell.down_cell and cell.up_cell and cell.up_cell.is_damaged:
                #            cell.data = "J"
                #            print(f"Update {cell=}")
                #            changes += 1
                #        elif not cell.up_cell and cell.down_cell and cell.down_cell.is_damaged:
                #            cell.data = "7"
                #            print(f"Update {cell=}")
                #            changes += 1

                #    else:
                #        print("WTF left ?")
                #elif cell.right_cell and cell.right_cell.data in ["-", "F", "L"]:
                #    # L
                #    if cell.up_cell and cell.up_cell.data in ["|", "7", "F"]:
                #        cell.data = "J"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    # F
                #    elif cell.down_cell and cell.down_cell.data in ["|", "J", "L"]:
                #        cell.data = "F"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    else:
                #        print("WTF right ?")
                #elif cell.down_cell and cell.down_cell.data in ["|", "L", "J"]:
                #    # L
                #    if cell.up_cell and cell.up_cell.data in ["|", "7", "F"]:
                #        cell.data = "|"
                #        print(f"Update {cell=}")
                #        changes += 1
                #    else:
                #        print("WTF down ?")
                #elif len(neighbors) == 2:

                #    if not cell.up_cell or cell.up_cell not in neighbors:
                #        if not cell.left_cell or cell.left_cell not in neighbors:
                #            cell.data = "F"
                #            print(f"Update {cell=}")
                #            changes += 1
                #        elif not cell.right_cell or cell.right_cell not in neighbors:
                #            cell.data = "7"
                #            print(f"Update {cell=}")
                #            changes += 1
                #        else:
                #            print("WTF2 ?")
                #            input()
                #    elif not cell.down_cell or cell.down_cell not in neighbors:
                #        if not cell.left_cell or cell.left_cell not in neighbors:
                #            cell.data = "L"
                #            print(f"Update {cell=}")
                #            changes += 1
                #        elif not cell.right_cell or cell.right_cell not in neighbors:
                #            cell.data = "J"
                #            print(f"Update {cell=}")
                #            changes += 1
                #        else:
                #            print("WTF3 ?")
                #            input()
                #    else:
                #        print("TODO")
                #        print(f"{cell=}")
                #        input()

                #elif len(neighbors) > 3:
                #    print("Filter TODO")
                #    pass
                #else:
                #    print("???")
        if changes:
            print(f"Got {changes=}")
        else:
            break
    return grid.time_to_print

def solve_part2(data):
    pass

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 290521

    data = load_data("test2.txt")
    result = solve_part1(data)
    print(f'test2 is {result}')
    assert result == 50104

    data = load_data("test3.txt")
    result = solve_part1(data)
    print(f'test3 is {result}')
    assert result == 1853455


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_test_data()
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == 662985

    data = load_data("test3.txt")
    result = solve_part2(data)
    print(f'test3 is {result}')
    assert result == 2663193


def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
