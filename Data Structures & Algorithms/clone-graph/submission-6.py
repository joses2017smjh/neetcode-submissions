"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        clonehash = {}
        def clonegraph(node):
            if node is None:
                return None
            if node in clonehash:
                return clonehash[node]
            copy = Node(node.val)
            clonehash[node] = copy
            for nei in node.neighbors:
                copy.neighbors.append(clonegraph(nei))
            return copy
        return clonegraph(node)