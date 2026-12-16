import os
from _heapq import heappush, heappop, heapify


def main():
    name = os.listdir('/input')[0]
    with open('/input/' + name, 'rb') as f:
        a = list(map(int, f.read().split()))
    push = heappush
    pop = heappop
    out = []
    p = 1
    for _ in range(a[0]):
        n, m, s = a[p], a[p + 1], a[p + 2]
        p += 3
        adj = [[] for _ in range(n)]
        dist = [1 << 62] * n
        heap = []
        for h in a[p:p + s]:
            if dist[h]:
                dist[h] = 0
                heap.append(h)
        p += s
        heapify(heap)
        end = p + 3 * m
        for u, v, w in zip(a[p:end:3], a[p + 1:end:3], a[p + 2:end:3]):
            if u != v:
                adj[u].append((v << 20) | w)
        p = end
        cnt = 0
        total = 0
        while heap:
            x = pop(heap)
            d = x >> 13
            u = x & 8191
            if d != dist[u]:
                continue
            cnt += 1
            total += d
            if cnt == n:
                break
            for e in adj[u]:
                nd = d + (e & 1048575)
                v = e >> 20
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f'{cnt} {total}')
    with open('/output/' + name[:-3] + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


main()
