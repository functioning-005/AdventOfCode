from typing import Optional, Iterable
from itertools import chain, accumulate, tee, islice
from more_itertools import ilen, pairwise, first
from math import trunc

import time
import sys


def part_1(values: Iterable[int], starting_point: int) -> int:
    result = map(lambda ele: abs(ele) % 100, accumulate(chain([starting_point], values)))

    return ilen(filter(lambda ele: ele == 0, result)) - (1 if starting_point==0 else 0)


def part_2_helper(state_triple: tuple[int, int, int]) -> int:
    step, current, start = state_triple
    n_rotations = abs(trunc(step/100))

    if start==current==0:
        value = 0
    elif current==0:
        value = 1
    elif start == 0:
        value = 0
    else:
        if step<0:
            value = 1 if start-(abs(step) % 100) < 0 else 0
        elif step>0:
            value = 1 if start+(abs(step) % 100) > 100 else 0
        else:
            value = 0

    return n_rotations + value
    

def part_2_iter(values: Iterable[int], starting_point: int, n_zeroes: int = 0) -> int:
    """
        values: Iterable[int] - contains the steps to be taken
        starting_point: int - the starting value of the sequence
        current: int - 1
    """
    def mod(b: int, m: int=100) -> int:
        return b % m
    
    def diff(pair: tuple[int, int]) -> int:
        a, b = pair
        return a-b

    _values_copies = tee(values, 3)

    steps = _values_copies[0]
    current = map(mod, accumulate(chain([starting_point], _values_copies[1])))
    starts = map(mod, map(diff, zip(current, _values_copies[2])))

    return sum(map(part_2_helper, zip(steps, current, starts)))

    
def main(input_file: TextIO) -> None:
    t1 = time.perf_counter()

    with open(input_file) as f:
        values = tee(map(lambda line: (-1 if line[0].upper() == 'L' else 1)*int(line[1:]), f))
        
        solution_part_1 = part_1(values[0], 50)
        
        sys.setrecursionlimit(5000)
        solution_part_2 = part_2_iter(values[1], 50)
        sys.setrecursionlimit(1000)

    t2 = time.perf_counter()
    print(f"Solution 1: {solution_part_1}")
    print(f"Solution 2: {solution_part_2}")
    print(f"Time elapsed: {t2-t1}")

if __name__ == "__main__":
    main("data.txt")