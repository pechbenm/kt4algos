import sys
from heapq import heapreplace, heappop


def main():
    data = sys.stdin.buffer.read().split()
    n, m, k = int(data[0]), int(data[1]), int(data[2])
    a = list(map(int, data[3:3 + n]))
    b = list(map(int, data[3 + n:3 + n + m]))
    OFFSET = 2 * 10 ** 9
    MASK = (1 << 18) - 1

    b0 = b[0]
    heap = [((a[i] + b0 + OFFSET) << 36) | (i << 18) for i in range(min(n, k))]

    for _ in range(k - 1):
        key = heap[0]
        j = (key & MASK) + 1
        if j < m:
            i = (key >> 18) & MASK
            heapreplace(heap, ((a[i] + b[j] + OFFSET) << 36) | (i << 18) | j)
        else:
            heappop(heap)
    print((heap[0] >> 36) - OFFSET)


main()
