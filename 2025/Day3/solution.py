import itertools as it
import more_itertools as m_it

def part_1_solution(inp: list[str]) -> int:
  def func(code: str) -> int:
    a = map(lambda digit: (digit, list(m_it.split_at(code, lambda c: c==str(digit)))), reversed(range(0,10)))
    b = next(it.takewhile(lambda ls: len(ls)>1, a))

    return (str(b[0]), str(b[0] if filter(lambda ls: ls == [], b) else max(map(lambda ls: map(int, ls[1]), b))))

  return list(map(func, inp))

def main():
  a = [
      "987654321111111",
      "811111111111119",
      "234234234234278",
      "818181911112111"
    ]
  # Should be 357

  #xd = "123459717528888889"
  #a = map(lambda digit: (digit, list(m_it.split_at(xd, lambda c: c==str(digit)))), reversed(range(0,10)))
  #b = next(it.takewhile(lambda ls: len(ls)>1, a))
  #c = str(b[0])+str(b[0] if filter(lambda ls: ls == [], b) else max(map(lambda ls: map(int, ls[1]), b)))

  #print(c)
  print(part_1_solution(a))

if __name__=='__main__':
  main()