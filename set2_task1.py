import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = list(map(int, data[1:1 + 3 * n:3]))
    left = list(map(int, data[2:2 + 3 * n:3]))
    right = list(map(int, data[3:3 + 3 * n:3]))

    level = [0]
    sums = []
    while level:
        sums.append(sum([values[v] for v in level]))
        nxt = []
        for v in level:
            l = left[v]
            if l != -1:
                nxt.append(l)
            r = right[v]
            if r != -1:
                nxt.append(r)
        level = nxt
    print(" ".join(map(str, sums)))


main()
