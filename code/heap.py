# Write kthLargest(arr, k) with the size-k heap pattern. Then I'll run it against [3,2,1,5,6,4], k=2 → 5
import heapq

def kthLargest(arr, k):
    h = []
    for i in arr:
        heapq.heappush(h, i)
        if len(h) > k:
            heapq.heappop(h)
    return h[0]


print(kthLargest([3, 2, 1, 5, 6, 4], 2))          # 5
print(kthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # 4