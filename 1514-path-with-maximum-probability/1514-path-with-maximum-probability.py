import heapq

class Solution:
    def maxProbability(self, n, edges, succProb, start, end):
        adj = [[] for i in range(n)]

        for i in range(len(edges)):
            u, v = edges[i]
            p = succProb[i]

            adj[u].append((v, p))
            adj[v].append((u, p))

        q = [(-1, start)]
        prob = [0] * n
        prob[start] = 1

        while q:
            p, node = heapq.heappop(q)
            p = -p

            if node == end:
                return p

            if p < prob[node]:
                continue

            for nei, edge_prob in adj[node]:
                new_prob = p * edge_prob

                if new_prob > prob[nei]:
                    prob[nei] = new_prob
                    heapq.heappush(q, (-new_prob, nei))

        return 0