import sys


def main():
    data = sys.stdin.buffer.read().split()
    n = int(data[0])
    values = list(map(int, data[1:1 + 3 * n:3]))
    left = list(map(int, data[2:2 + 3 * n:3]))
    right = list(map(int, data[3:3 + 3 * n:3]))

    order = [0]
    for v in order:
        if left[v] != -1:
            order.append(left[v])
        if right[v] != -1:
            order.append(right[v])

    down = [0] * n  
    best = None
    for v in reversed(order):
        gl = down[left[v]] if left[v] != -1 else 0
        gr = down[right[v]] if right[v] != -1 else 0
        if gl < 0:
            gl = 0
        if gr < 0:
            gr = 0
        val = values[v]
        down[v] = val + (gl if gl > gr else gr)
        through = val + gl + gr  
        if best is None or through > best:
            best = through
    print(best)


main()
