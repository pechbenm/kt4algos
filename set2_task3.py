import sys
from heapq import heappush, heappop, heappushpop


def fmt(t):
    """t - удвоенная медиана (целое число); печатаем t / 2 с одним знаком."""
    a = -t if t < 0 else t
    s = f"{a >> 1}.{5 if a & 1 else 0}"
    return "-" + s if t < 0 else s


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])

    lo = [] 
    hi = []  
    out = []
    for token in data[1:1 + n]:
        x = int(token)
        heappush(hi, -heappushpop(lo, -x))
        if len(hi) > len(lo):
            heappush(lo, -heappop(hi))
        if len(lo) > len(hi):
            out.append(fmt(-2 * lo[0]))
        else:
            out.append(fmt(hi[0] - lo[0]))
    print(" ".join(out))


main()
