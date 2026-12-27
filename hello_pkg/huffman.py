import heapq
from collections import Counter


def compress(text):
    freq = Counter(text)
    heap = [[weight, [char, ""]] for char, weight in freq.items()]
    heapq.heapify(heap)
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for pair in lo[1:]:
            pair[1] = "0" + pair[1]
        for pair in hi[1:]:
            pair[1] = "1" + pair[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])
    codes = {char: code for char, code in heap[0][1:]}
    bits = "".join(codes[ch] for ch in text)
    return bits, codes


def decompress(bits, codes):
    reverse = {code: char for char, code in codes.items()}
    out = []
    buffer = ""
    for bit in bits:
        buffer += bit
        if buffer in reverse:
            out.append(reverse[buffer])
            buffer = ""
    return "".join(out)
