from collections import defaultdict
class Solution:
    def __init__(self):
        self.ans = []

    def dfs(self, node, end, graph, path):
        if node == end:
            self.ans.append(path)
            return 
        for nei in graph[node]:
            self.dfs(nei, end, graph, path + [nei])

    def bfs(self, start, end, graph):
        q = deque()
        q.append([start, [start]])

        while len(q):
            node, path = q.popleft()
            if node == end:
                self.ans.append(path)
                continue

            for nei in graph[node]:
                q.append([nei, path + [nei]])

    
    def allPathsSourceTarget(self, graph: list[list[int]]) -> list[list[int]]:
        #self.dfs(0, len(graph)-1, graph, [0])
        self.bfs(0, len(graph)-1, graph)
        return self.ans

        
