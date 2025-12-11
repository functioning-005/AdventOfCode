import more_itertools as it
import sys

sys.setrecursionlimit(1000002)

helper = lambda x: 1 if x % 2 == 0 else 0
def recursive_generator(steps: Optional[Iterable[int]], target: int=0) -> int:
    x = it.first(lis,None)

    match x is None:
        case True:
            yield target

        case False: 
            yield from recursive_generator(steps, target + helper(x))

res = recursive_generator(iter(range(999999)))
print(next(res))
