
from collections import defaultdict, deque
class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:
        next_group = m

        for i in range(n):
            if group[i] == -1:
                group[i] = next_group
                next_group += 1

        total_groups = next_group

        item_adj = defaultdict(list)
        item_indegree = [0] * n

        group_adj = defaultdict(list)
        group_indegree = [0] * total_groups

        seen_group_edges = set()

        for curr in range(n):
            g_curr = group[curr]

            for prev in beforeItems[curr]:

                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                g_prev = group[prev]

                if g_prev != g_curr and (g_prev, g_curr) not in seen_group_edges:

                    seen_group_edges.add((g_prev, g_curr))
                    group_adj[g_prev].append(g_curr)
                    group_indegree[g_curr] += 1

        def topo_sort(nodes_count, adj, indegree):

            q = deque([
                i for i in range(nodes_count)
                if indegree[i] == 0
            ])

            order = []

            while q:
                u = q.popleft()
                order.append(u)

                for v in adj[u]:
                    indegree[v] -= 1

                    if indegree[v] == 0:
                        q.append(v)

            return order if len(order) == nodes_count else []

        sorted_items = topo_sort(n, item_adj, item_indegree)

        if not sorted_items:
            return []

        sorted_groups = topo_sort(
            total_groups,
            group_adj,
            group_indegree
        )

        if not sorted_groups:
            return []

        items_by_group = defaultdict(list)

        for item in sorted_items:
            items_by_group[group[item]].append(item)

        result = []

        for g in sorted_groups:
            result.extend(items_by_group[g])

        return result