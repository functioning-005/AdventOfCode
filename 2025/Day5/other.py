import time

def parse_input(data: str):
    """Parse the input data into two blocks:
    - inclusive ranges (list of [start, end])
    - and available IDs (list of IDs)
    """
    inclusive_ranges, available_ids = data.split("\n\n")
    inclusive_ranges = [list(map(int, line.split("-"))) for line in inclusive_ranges.splitlines()]
    available_ids = list(map(int, available_ids.splitlines()))

    return inclusive_ranges, available_ids


def merge_intervals(intervals: list[list]) -> list[list]:
    """ 
    Takes intervals in the form [[a, b][c, d][d, e]...]
    Intervals can overlap. Compresses to minimum number of non-overlapping intervals. 
    """
    intervals.sort() # Sort intervals by start; if same start, sort by end
    stack = []
    stack.append(intervals[0])
    
    # First interval already added. Process the rest.
    for interval in intervals[1:]:
        # Check for overlapping interval
        if stack[-1][0] <= interval[0] <= stack[-1][-1]:
            stack[-1][-1] = max(stack[-1][-1], interval[-1])
        else:
            stack.append(interval)
      
    return stack

def part2(data: str):
    # ...
    merged_ranges = merge_intervals(parse_input(data)[0])
    
    total_fresh_ids = sum(end - start + 1 for start, end in merged_ranges)
    return total_fresh_ids


d = open("data.txt", 'r').read()

t1 = time.perf_counter()
res = part2(d)
t2 = time.perf_counter()
print(res)
print(t2-t1)