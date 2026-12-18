import sys
from heapq import heappush, heappop


def fmt(t):
    """t - удвоенная медиана (целое число); печатаем t / 2 с одним знаком."""
    a = -t if t < 0 else t
    s = f"{a >> 1}.{5 if a & 1 else 0}"
    return "-" + s if t < 0 else s


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    a = list(map(int, data[2:2 + n]))

    lo = []      
    hi = []       
    delayed = {} 
    lo_size = 0   
    hi_size = 0

    def prune_lo():
        while lo:
            x = -lo[0]
            c = delayed.get(x, 0)
            if c:
                delayed[x] = c - 1
                heappop(lo)
            else:
                break

    def prune_hi():
        while hi:
            x = hi[0]
            c = delayed.get(x, 0)
            if c:
                delayed[x] = c - 1
                heappop(hi)
            else:
                break

    out = []
    for i in range(n):
        x = a[i]
        if lo_size == 0 or x <= -lo[0]:
            heappush(lo, -x)
            lo_size += 1
        else:
            heappush(hi, x)
            hi_size += 1
        if lo_size > hi_size + 1:
            heappush(hi, -heappop(lo))
            lo_size -= 1
            hi_size += 1
            prune_lo()
        elif lo_size < hi_size:
            heappush(lo, -heappop(hi))
            hi_size -= 1
            lo_size += 1
            prune_hi()

        if i >= k:
            y = a[i - k]
            delayed[y] = delayed.get(y, 0) + 1
            if y <= -lo[0]:
                lo_size -= 1
                if y == -lo[0]:
                    prune_lo()
            else:
                hi_size -= 1
                if hi and y == hi[0]:
                    prune_hi()
            if lo_size > hi_size + 1:
                heappush(hi, -heappop(lo))
                lo_size -= 1
                hi_size += 1
                prune_lo()
            elif lo_size < hi_size:
                heappush(lo, -heappop(hi))
                hi_size -= 1
                lo_size += 1
                prune_hi()

        if i >= k - 1:
            if k & 1:
                out.append(fmt(-2 * lo[0]))
            else:
                out.append(fmt(hi[0] - lo[0]))
    print(" ".join(out))


main()
