
from collections import deque

class Solution:
    def sortItems(self, n, m, group, beforeItems):
        # Assign a unique group to every ungrouped item
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create two graphs:
        # Item graph: dependencies between individual items
        # Group graph: dependencies between different groups
        itemGraph = [[] for _ in range(n)]
        groupGraph = [[] for _ in range(m)]

        itemIndegree = [0] * n
        groupIndegree = [0] * m

        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    # Same group: add item dependency
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1
                else:
                    # Different groups: add group dependency
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort helper
        def topoSort(graph, indegree, size):
            q = deque()

            for i in range(size):
                if indegree[i] == 0:
                    q.append(i)

            result = []

            while q:
                node = q.popleft()
                result.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return result if len(result) == size else []

        # Sort groups
        sortedGroups = topoSort(groupGraph, groupIndegree, m)

        if not sortedGroups:
            return []

        # Sort individual items
        sortedItems = topoSort(itemGraph, itemIndegree, n)

        if not sortedItems:
            return []

        # Collect sorted items belonging to each group
        groupItems = [[] for _ in range(m)]

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Combine items according to sorted group order
        result = []

        for g in sortedGroups:
            result.extend(groupItems[g])

        return result
