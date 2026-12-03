#!/usr/bin/env python

import sys
sys.path.append("../../")
from utils import Grid, Cell
  
class CustomCell(Cell):
    @property
    def is_tree(self):
        return self.data == "#"
    

class CustomGrid(Grid):
    pass


def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


def solve_part1(data):
    grid = CustomGrid(data, cell_obj=CustomCell)

    # On part du débit 0,0
    # On test taille 1 à max(bas ou droite)
    # si ça match on compte
    # sinon on incrémente
    found = 0
    for row in range(grid.rows):
        for col in range(grid.cols):
            cell = grid.get_cell(row, col)
            if not cell.is_tree:
                continue
            # On test taille 1 à max(bas ou droite)

            # Si en bas -> ça sert à rien
            if row == grid.rows - 1:
                continue
            # Si à droite -> ça sert à rien
            if col == grid.cols - 1:
                continue

            min_row_size = 1
            max_row_size = grid.rows - row
            min_col_size = 1
            max_col_size = grid.cols - col

            for r_range in range(1, max_row_size):
                for c_range in range(1, max_col_size):
                    r_test = row + r_range
                    c_test = col + c_range
                    if r_test >= grid.row or c_test >= grid.cols:
                        continue

            #print(f"{cell=} {min_row_size=} {max_row_size=} {min_col_size=} {max_col_size=}")
            range_to_test = range(1, min(max_row_size, max_col_size))
            for size in range_to_test:
                if not grid.get_cell(row + size, col).is_tree:
                    continue
                if not grid.get_cell(row, col + size).is_tree:
                    continue
                if not grid.get_cell(row + size, col + size).is_tree:
                    continue
                print(f"Found {cell} {size=}")
                found += 1
    return found

def solve_part2(data):
    grid = CustomGrid(data, cell_obj=CustomCell)
    print("===============")
    print(grid)
    print("===============")

    found = 0

    for row in range(grid.rows):
        for col in range(grid.cols):
            cell = grid.get_cell(row, col)
            print(f"testing {cell=}")

            if cell.is_tree:

                for test_row in range(cell.row + 1, grid.rows):
                    for test_col in range(cell.col, grid.cols):
                        if grid.get_cell(test_row, test_col).is_tree:
                            delta_row = test_row - row
                            delta_col = test_col - col

                            # On a deux points du carré, il faut faire 90° pour les 2 autres
                            t1_row = row + delta_col
                            t1_col = col - delta_row
                            if t1_row >= grid.rows:
                                continue
                            if t1_col < 0:
                                continue
                            if not grid.get_cell(t1_row, t1_col).is_tree:
                                continue

                            t2_row = test_row + delta_col
                            t2_col = test_col - delta_row
                            if t2_row >= grid.rows:
                                continue
                            if t2_col < 0:
                                continue
                            if not grid.get_cell(t2_row, t2_col).is_tree:
                                continue
                            print(f"Found {cell} {grid.get_cell(test_row, test_col)}")
                            found += 1
    return found



def test_part1():
    data = load_data("test1.txt")
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 1

    data = load_data("test2.txt")
    result = solve_part1(data)
    print(f'test2 is {result}')
    assert result == 2

    data = load_data("test5.txt")
    result = solve_part1(data)
    print(f'test5 is {result}')
    assert result == 5

    data = load_data("test30.txt")
    result = solve_part1(data)
    print(f'test30 is {result}')
    assert result == 30


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_data("p2_test1.txt")
    result = solve_part2(data)
    print(f'test1 is {result}')
    assert result == 1

    data = load_data("p2_test1_2.txt")
    result = solve_part2(data)
    print(f'test1_2 is {result}')
    assert result == 1

    data = load_data("p2_test1_3.txt")
    result = solve_part2(data)
    print(f'test1_3 is {result}')
    assert result == 1

    data = load_data("p2_test1_4.txt")
    result = solve_part2(data)
    print(f'test1_4 is {result}')
    assert result == 1

    data = load_data("p2_test5.txt")
    result = solve_part2(data)
    print(f'test5 is {result}')
    assert result == 5

    data = load_data("p2_test6.txt")
    result = solve_part2(data)
    print(f'test6 is {result}')
    assert result == 6

    data = load_data("p2_test6_2.txt")
    result = solve_part2(data)
    print(f'test6_2 is {result}')
    assert result == 6

    data = load_data("p2_test196.txt")
    result = solve_part2(data)
    print(f'test196 is {result}')
    assert result == 196



def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


#test_part1()
#part1()
test_part2()
part2()
