from typing import Optional

# Definition for a Node.
# class Node:
#     def __init__(self, val = 0, neighbors = None):
#         self.val = val
#         self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return None
            
        old_to_new = {}
        
        def dfs(curr: 'Node') -> 'Node':
            if curr in old_to_new:
                return old_to_new[curr]
            
            # 1. Create and register the clone BEFORE recursing on neighbors (breaks cycles)
            copy = Node(curr.val)
            old_to_new[curr] = copy
            
            # 2. Recursively clone all neighbors
            for nei in curr.neighbors:
                copy.neighbors.append(dfs(nei))
                
            return copy
            
        return dfs(node)