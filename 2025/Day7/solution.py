import time
import itertools as it
import more_itertools as m_it
from dataclasses import dataclass
from typing import Iterable, Callable, Optional

type Source = str
type Splitters = Iterable[int]
type Passthroughs = int


@dataclass
class TachyonManifold:
    """
        An abstraction of the features that generate a Tachyon Manifold
    """
    source: Source
    #passthroughs: Passthroughs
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
    
    decomposition_of_data = filter(None, map(locate_splitter, data))
    
    return TachyonManifold(source, decomposition_of_data)




def count_splits(splitter_locations: Splitters, collisions: int=0, lag: Optional[Splitters]=None) -> int:
    match lag is None: #Initial condition
        case True:
            #print("Initialize")
            #print('\n')
            yield from count_splits(splitter_locations, collisions, next(splitter_locations))

        case False:
            current = next(splitter_locations, None)

            match current is None:
                case True:
                    #print(list(lag))
                    yield collisions+1
                case False:
                    _current_copies = it.tee(current,3)
                    _lag_copies = it.tee(lag)

                    set_neighborhood = lambda location: (location-1, location+1)
                    neighborhood = set(m_it.collapse(map(set_neighborhood, _lag_copies[0])))
                    
                    is_in_neighborhood = lambda neighbor: ((True, None) if neighbor in neighborhood else (False, neighbor))
                    new_neighborhood = zip(*map(is_in_neighborhood, _current_copies[0]))
                    #_new_neighborhood_copies = it.tee(new_neighborhood, 3)
                    
                    a = sum(next(new_neighborhood))
                    collisions = collisions+a
                    
                    holdouts = filter(None, next(new_neighborhood))
                    _copies_holdouts = it.tee(holdouts)

                    new_neighbors = _current_copies[1] if next(_copies_holdouts[0], None) is None else it.chain(_copies_holdouts[0], _current_copies[1])
                    _new_neighbors_copies = it.tee(new_neighbors)

                    print("Lag:", list(_lag_copies[1]))
                    print("Current neighborhood:", list(_current_copies[2]))
                    print("Beams:", set(neighborhood))
                    print("Did not collide:", list(_copies_holdouts[1]))
                    print(a)
                    print('\n')

                    yield from count_splits(splitter_locations, collisions, _new_neighbors_copies[1])


def main(SUBMISSION_MODE: bool = False):
    input_file = "data" if SUBMISSION_MODE==True else "practice"

    with open(f"{input_file}.txt") as f:
        lines = map(lambda line: line.rstrip('\n'), f.readlines())
    
    a = locate_splitters(lines).splitters
    print(next(count_splits(a)))
    #print(list(next(a)))       


    #print(list(map(list, a)))
    #print(set(find_beams(map(list, a))))
    #print(sum(process_tachyons(a)))
    
if __name__ == "__main__":
    main()