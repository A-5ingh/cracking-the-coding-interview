import heapq


def kthLargest(arr, k):
    h = []
    for x in arr:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)
    return h[0]


if __name__ == "__main__":
    assert kthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kthLargest([1], 1) == 1
    print("all tests pass")
