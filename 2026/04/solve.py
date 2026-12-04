#!/usr/bin/env python

colors = ["r", "o", "y", "g", "b", "v"]

def load_test_data():
    return load_data("test.txt")

def load_data(filename="input.txt"):
    data = []
    with open(filename, 'r') as f:
        for r in f.readlines():
            data.append(r.strip())
    return data


def pattern_match(p1, p2):
    return p1 == p2

def get_colors_at_index(index, pattern, code):
    # Look next index
    next_index = index + len(pattern)
    while next_index < len(code):
        val = code[next_index]
        # print(f"{index=} {pattern=} {code=} {next_index=} {val=}")
        if val != "?":
            # print("Returning this color")
            return [val]
        else:
            next_index += len(pattern)
    # print("All ? return all colors or only one ?")
    return colors

def generate_patterns(pattern, code):
    if "?" not in pattern:
        return [pattern]

    results = []
    for i in range(len(pattern)):
        cur = pattern[i]
        temp_results = []
        if cur == "?":
            if not results:
                ok_colors = get_colors_at_index(i, pattern, code)
                temp_results = ok_colors
            else:
                for result in results:
                    ok_colors = get_colors_at_index(i, pattern, code)
                    for new in ok_colors:
                        temp_results.append(result + new)
        else:
            if not results:
                temp_results = [cur]
            else:
                for result in results:
                    temp_results.append(result + cur)
        results = temp_results


    # print(f"{pattern=} {results=}")
    return results

def barcode_part1(code):

    for size_to_test in range(1, len(code)):
        print(f"Testing size={size_to_test}")
        root_pattern = code[0:size_to_test]

        for pattern in generate_patterns(root_pattern, code):
            match = True

            for index in range(len(pattern)):
                wanted = pattern[index]
                test_index = index + len(pattern)
                while test_index < len(code):
                    test = code[test_index]
                    # print(f"Testing {index=} with index={test_index} ({test} vs {wanted})")
                    if test != "?" and test != wanted:
                        match = False
                        break
                    else:
                        test_index += len(pattern)
                if not match:
                    break
            if match:
                print(f"{pattern=} match for {code=}")
                return size_to_test
    return len(code)


def solve_part1(data):
    result = 0
    for barcode in data:
        r = barcode_part1(barcode)
        print(f"{barcode=} result {r}")
        result += r
    return result


def solve_part2(data):
    code = ''.join(data)
    for size_to_test in range(1, len(code)):
        pattern = code[0:size_to_test]
        print(f"Testing size={size_to_test}")

        match = True
        # On va tester le 0 du pattern avec tous les suivants
        #   Si cur ? => Les autres doivents être ? jusqu'à pas comme ça
        #   Si cur color => Les autres doivent être ? ou color
        for index in range(len(pattern)):
            cur_value = pattern[index]
            next_index = index + len(pattern)
            while next_index < len(code):
                next_value = code[next_index]
                if cur_value == "?":
                    if next_value == "?":
                        pass
                    else:
                        cur_value = next_value
                else:
                    if next_value == "?":
                        pass
                    elif next_value != cur_value:
                        match = False
                        break
                    else:
                        pass
                next_index += len(pattern)
            if not match:
                break
        if not match:
            continue
        else:
            return size_to_test



def solve_part2_dumb(data):
    final_data = ''.join(data)
    return solve_part1([final_data])

def test_part1():
    data = load_test_data()
    result = solve_part1(data)
    print(f'test1 is {result}')
    assert result == 16


def part1():
    data = load_data()
    result = solve_part1(data)
    print(f'part1 is {result}')


def test_part2():
    data = load_data("test2.txt")
    result = solve_part2(data)
    print(f'test2 is {result}')
    assert result == 16

    data = load_test_data()
    result = solve_part2(data)
    print(f'test data for part 2 is {result}')



def part2():
    data = load_data()
    result = solve_part2(data)
    print(f'part2 is {result}')


test_part1()
part1()
test_part2()
part2()
