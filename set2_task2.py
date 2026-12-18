import sys
from collections import Counter


def main():
    data = sys.stdin.buffer.read().split()
    n, k = int(data[0]), int(data[1])
    counts = Counter(map(int, data[2:2 + n]))
    ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    print(" ".join(str(value) for value, _ in ordered[:k]))


main()
