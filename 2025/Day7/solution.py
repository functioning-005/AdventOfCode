import time
import itertools as it
import more_itertools as m_it
from dataclasses import dataclass
from typing import Iterable, Callable, Optional

type Source = str
type Splitters = list[int]
type Passthroughs = int

@dataclass
class TachyonManifold:
    """
        An abstraction of the features that generate a Tachyon Manifold
    """
    source: Source
    passthroughs: Passthroughs
    splitters: Splitters

def locate_splitters(data: list[str]) -> TachyonManifold:
    source = next(data)

    def locate_splitter(line: str) -> Iterable[list[int]]:
        splitter_location = zip(map(lambda c: c=='^', line), it.count())
        _copies_splitter_location = it.tee(splitter_location)

        match sum(map(m_it.first, _copies_splitter_location[0])) == 0:
            case True:
                return None
            case False:
                return map(m_it.last, filter(lambda pair: pair[0]==True, _copies_splitter_location[1]))
    
    decomposition_of_data = m_it.partition(lambda x: x is not None, map(locate_splitter, data))
    
    return TachyonManifold(source, decomposition_of_data[0], decomposition_of_data[1])


def process_tachyons(splitters: list[Splitters]) -> list[int]:
    def process_tachyon(splitter: splitters) -> int:
        _copies_splitter = it.tee(splitter)

        n_splitters: int = m_it.ilen(_copies_splitter[0])

        match n_splitters:
            case 1:
                return 2
            case _:
                pairwise_differences = m_it.pairwise(_copies_splitter[1]) 
                #[| 6 | 8 | 10 | .... | a | a+2 | a+4| ]
                #return list(pairwise_differences)
                #return list(map(lambda diff_pair: (m_it.last(diff_pair), m_it.first(diff_pair)-1), pairwise_differences))
                return 2*n_splitters-sum(map(lambda diff_pair: 1 if (m_it.last(diff_pair)-m_it.first(diff_pair)-1) == 1 else 0, pairwise_differences))

    return map(process_tachyon, splitters)

def main(SUBMISSION_MODE: bool = False):
    input_file = "data" if SUBMISSION_MODE==True else "practice"

    with open(f"{input_file}.txt") as f:
        lines = map(lambda line: line.rstrip('\n'), f.readlines())
    
    a = locate_splitters(lines).splitters
    
    #print(list(next(a)))
    print(sum(process_tachyons(a)))
    
if __name__ == "__main__":
    main()