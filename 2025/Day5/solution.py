import time
import itertools as it
import more_itertools as m_it
from dataclasses import dataclass
from typing import Iterable, Callable

type RawBounds = str
type Bounds = tuple[int, int]


@dataclass
class SolutionStructure:
    bounds: list[RawBounds]
    values: list[int] 
    part_1: int = 0
    part_2: int = 0



def refine_bounds(raw_bounds: list[RawBounds]) -> peekable[Bounds]:
    """
        Converts bounds from RawBounds to Bounds
        Sorts those bounds based on the first element
        Stores the result in a peekable
    """
    convert_to_bounds = map(lambda bound: tuple(map(int, bound.split('-'))), raw_bounds)
    
    return m_it.peekable(sorted(convert_to_bounds))


def collapse_bounds(bounds: peekable[Bounds], reduced_bounds: Iterable[Bounds] = iter([])) -> Iterable[Bounds]:
    current_bound = next(bounds, None)
    next_bound = bounds.peek(None)
    #print("Current and Next:",(current_bound, next_bound))

    match next_bound is None:
        case True:
            yield list(m_it.collapse(m_it.prepend(reduced_bounds, [current_bound]), base_type=tuple))
                    
        case False:
            match current_bound[1] < next_bound[0]: #Is the current upper less than the next lower?
                case True: #If so, they are non-overlapping and it gets appended to the reduced bounds
                    yield from collapse_bounds(bounds, reduced_bounds=m_it.prepend(reduced_bounds, [current_bound])) #New bound added
                case False: #Otherwise
                    match current_bound[1] > next_bound[1]: #Is the current upper greater than the next upper?
                        case True: #If so, skip that bound as it's entirely captured within the current bound
                            next(bounds)
                            bounds.prepend(current_bound) #By calling next(bounds) we skip the element that we peeked earlier, so we need to prepend the current bound back at the start
                            yield from collapse_bounds(bounds, reduced_bounds) #Unchanged

                        case False: #Otherwise, this constitutes a new bound
                            new_bound = (current_bound[0], next_bound[1])
                            #print("Current Bound here:", current_bound)
                            #print("Next Bound here:", next_bound)
                            #print("New Bound here:", new_bound)
                            #print('\n')
                            next(bounds) #Skip next bound 
                            bounds.prepend(new_bound) 
                            yield from collapse_bounds(bounds, reduced_bounds) #Run the function again with the new bound serving as the head


def within_bounds(values: list[int], bounds: Iterable[Bounds]) -> int:
    def is_value_in_bound(value: int) -> int:
        return any(map(lambda b: 1 if b[0]<=int(value)<=b[1] else 0, bounds))
    
    return sum(map(is_value_in_bound, values))


def sum_of_bounds(bounds: list[Bounds]) -> int:
    return sum(map(lambda bound: (bound[1]-bound[0])+1, bounds))


def main(SUBMISSION_MODE: bool = False):
    input_file = "data" if SUBMISSION_MODE==True else "practice"

    with open(f"{input_file}.txt") as f:
        lines = map(lambda line: line.rstrip('\n'), f.readlines())
    
    t1 = time.perf_counter()

    data = m_it.split_at(lines, lambda line: line=='')
    sol = SolutionStructure(next(data), map(int, next(data)))
    reduced_bounds = it.tee(collapse_bounds(refine_bounds(sol.bounds)))
    #sol.part_1 = within_bounds(sol.values, next(reduced_bounds[0]))
    sol.part_2 = sum_of_bounds(next(reduced_bounds[1]))

    t2 = time.perf_counter()

    print(f"Time elapsed: {t2-t1}.")
    print(f"The solution to Part 1 is: {sol.part_1}")
    print(f"The solution to Part 2 is: {sol.part_2}")
    
    #print(next(reduced_bounds))

if __name__ == '__main__':
    main(True)