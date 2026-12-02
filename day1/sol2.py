import heapq
from collections import Counter


with open("input.txt") as f:
    numbers = [int(line) for line in f]

numbers = Counter(numbers)

ret = numbers.most_common()[-3:]

s = 1
for v, f in ret:
    s *= v

print(s)
