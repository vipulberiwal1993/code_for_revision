# Graphs: revision notes

Cycle detection, bipartite check, topological sort and shortest paths, explained the way I'd explain it on a whiteboard.

[Cheat sheet](#cheat)[Basics](#basics)[When to use `seen`](#when-to-use-seen)[What is a cycle](#cycle)[Undirected cycles](#undir)[Bipartite](#bip)[Directed cycles](#dir)[Kahn's algo](#kahn)[Shortest path](#sp)

## Cheat sheet: what each traversal needs

| Task | You need |
| --- | --- |
| BFS / DFS, undirected | Visited array |
| BFS / DFS, directed | Visited array |
| Cycle, undirected, BFS | Visited array + parent stored in the queue as a tuple `(node, parent)` |
| Cycle, undirected, DFS | Visited array + parent passed as a method parameter |
| Cycle, directed, BFS | Kahn's algorithm (indegree). If any node is left over, there is a cycle |
| Cycle, directed, DFS | Visited array + `onPath` tracker array |

**Always loop over every node** (`for i in range(n)`), because the graph may be disconnected.

## Basics

Undirected graph: the edge exists in both directions between vertices (u, v).

Directed graph: the edge exists in one direction only, from u to v.

Path: a finite sequence of edges (reachable vertices) without repeating a vertex.

Degree (undirected only): the number of edges on a vertex. The total degree of the graph equals **2 × the number of edges**.

Indegree (directed): number of incoming edges. Outdegree: number of outgoing edges.

Tree: a connected graph without a cycle.

What does "seen" mean in traversal? DFS/BFS was already applied to this node. A node can be reached by many paths, so if it is seen, you are reaching it by a different path than before.

Seen vs cycle? Seen only says the node was explored. Finding a cycle needs a separate mechanism on top of it (parent for undirected, `onPath` for directed).

## When to use `seen` (and when not to)

Use a global `seen`/`visited` set when your goal is to **process each node once**, such as checking reachability, traversing a connected component, or detecting whether a node has already been explored. Once a node has been fully processed, reaching it again does not add useful work for those tasks, so skip it. This keeps a graph traversal efficient: **O(V + E)**.

Do **not** use one global `seen` set to skip a node when your goal is to **enumerate all distinct paths**. The same node can be reached by different prefixes, and each prefix may lead to a different complete path. Marking the node globally on the first visit would discard the other valid paths.

For path enumeration, keep track of the nodes on the **current path** instead. Add a node when you enter it and remove it when you backtrack. This prevents revisiting a node within the same path (and therefore avoids cycles when enumerating simple paths), while still allowing that node to be explored through another path. The current-path tracker is sometimes called `onPath` or a path-local `visited` set.

For example, in `A → C → D` and `B → C → D`, a global `seen` set may process `C` from `A` and then skip it from `B`. That is correct for reachability, where we only need to know whether nodes can be reached, but it would miss the distinct path `B → C → D` when listing all paths.

**Rule of thumb:**

- **Each node once?** Use global `seen`.
- **Every way/path matters?** Track membership in the current path, and backtrack; do not globally mark a node as permanently done just because one path reached it.

There are task-specific exceptions: for example, dynamic programming can memoize a node's result when that result is independent of the path used to reach it. But that is different from using `seen` to suppress alternate paths during path enumeration.

## What is a cycle?

You go from vertex A to vertex B using a path. If there is **another** path that gets you **back** to A from B, the graph has a cycle.

The word **"back"** is the whole point. Before the precise definition, the graph's type matters: a picture of A and B with two arrows can't be answered as "cycle or not" until you know whether it is directed or undirected.

Whiteboard: cycle definition, undirected representation, directed vs undirected

Cycle basics: an undirected edge A—B is stored as A→B and B→A, but that is not a cycle. You need at least 3 nodes.

- **Directed:** A→B and B→A gives a cycle (2 nodes are enough).
- **Undirected:** A—B is one single path. The two arrows are only the math/adjacency-list representation. Extra parallel edges between A and B are not an extra path. The smallest cycle needs **3 nodes**.
- When you think about an undirected graph, think only in its undirected form. Don't confuse it with the two-arrow form.

### Trap: "two different paths to the same node means a cycle"

Not precise. Take A→B→D and A→C→D. In an **undirected** graph that is a cycle. In a **directed** graph it is not, because you cannot come **back** to A. So the definition with "back" is the general one.

Whiteboard: why two paths are not enough to define a cycle

Two paths to D exist in both graphs, but only the undirected one has a cycle.

## Cycle in an undirected graph

The DFS and BFS algorithms for finding cycles are **different** for directed and undirected graphs. For undirected you need only 3 things:

1. **Visited** map. If not visited, mark it and go to that neighbour.
2. **Parent** (the node you came from). Pass it along so you don't walk straight back. If a neighbour is visited **and is not the parent**, that is a cycle. The parent is always visited because it came before the current node.
3. **Loop over all nodes** for disconnected graphs.

### DFS

Pass the parent as a parameter of the dfs method. [Video with code](https://www.youtube.com/watch?v=zQ3zgFypzX4&list=PLgUwDviBIf0oE3gA41TKO2H5bHpPd7fzn&index=13)

### BFS

Put the parent in the queue as a pair (tuple). [Video with code](https://www.youtube.com/watch?v=BPlrALf1LDU&list=PLgUwDviBIf0oE3gA41TKO2H5bHpPd7fzn&index=12)

### Time complexity

Each node iterates over its edges (its degree), and the sum of degrees is 2E. Total: **O(V + 2E) = O(V + E)**.

## Graph bipartition

A graph is bipartite if its nodes can be split into two independent sets A and B so that **every edge connects a node in A to a node in B**.

- Graphs with no cycles (linear graphs, trees) are always bipartite.
- A graph whose cycles are all of even length is bipartite.
- A graph with an odd-length cycle can **never** be bipartite.

Two sets of nodes with edges only going between the sets

Every edge goes across: yellow set to red set, never inside a set.

Why only for undirected graphs? Colouring needs a path to every node. A directed edge gives you only one way across. Example: edges `[[A,B],[C,B]]` is A → B ← C. Colour A red, then B yellow, but you cannot follow the edges from B to C to infer C's colour. The usual bipartite check is defined for undirected graphs.

### BFS colouring (Is Graph Bipartite?)

`seen` does double duty: it is the colour **and** the visited flag (`-1` = unvisited, `0/1` = colours). Because a coloured node is already seen, you never add it to the queue again.

```
from collections import deque

class Solution:
    def check(self, graph, i, seen):
        q = deque([i])
        seen[i] = 0
        while q:
            node = q.popleft()
            for nei in graph[node]:
                if seen[nei] == seen[node]:     # same colour on both ends
                    return False
                if seen[nei] == -1:             # uncoloured: give opposite colour
                    seen[nei] = 1 - seen[node]
                    q.append(nei)
        return True

    def isBipartite(self, graph):
        seen = [-1] * len(graph)
        for i in range(len(graph)):             # disconnected graphs
            if seen[i] == -1 and not self.check(graph, i, seen):
                return False
        return True
```

## Cycle in a directed graph

### Why the undirected algorithm fails

The undirected logic: walk a path, explore neighbours, use a parent check to avoid stepping back, and if you meet a node that is already visited and not the parent, a cycle exists. In a directed graph, an edge to an already visited node does not necessarily lead back to the current path; it may be a cross edge to a node explored earlier.

Whiteboard: undirected cycle algorithm gives a wrong answer on a directed graph

DFS from 1 goes 1→2→3→4, comes back and goes 5→6→4. Node 4 is seen and is not 6's parent, so it says "cycle". Wrong!

### DFS: visited + onPath

- **seen** is the same as visited.
- **onPath** tracks the nodes of the *current* path. Add a node as DFS goes in, remove it on the way back (like backtracking).
- **Detect a cycle:** if you see an `onPath` node again, the graph has a cycle.
- **Why visited too?** The path grows and shrinks as DFS runs. In a disconnected graph you don't want to run DFS again from nodes that are already visited.
- **Tracking the path:** instead of passing a path list into every call, keep one array and set/unset it as DFS expands or retreats.

Whiteboard: cycle detection in directed graph using DFS with onPath array

DFS directed-graph template. Path [1,2,3,4,1]: node 1 comes again while still on the path.

```
def dfs(node, G):
    seen[node] = True
    onPath[node] = True                # set
    for nei in G[node]:
        if onPath[nei]:                # already on current path: cycle
            return False
        if not seen[nei]:
            if not dfs(nei, G):        # pass the "cycle found" result upward
                return False
    onPath[node] = False               # reset while backtracking
    return True                        # no cycle from this node
```

**Time complexity: O(V + E).** Each node is visited once and each directed edge is explored once.

### BFS: why the path tracker is a bad idea

The same idea (a path tracker) would work for BFS, but it is inefficient. BFS moves in waves and never comes back along a path, so you can't reset the path variable. You would have to store the whole path for each queue entry, which can use a lot of memory and repeat work.

Whiteboard: cycle detection in directed graph using BFS, why it is inefficient

Queue of (node, path) pairs. For 1→2→3→1 the path [1,2,3] already contains 1, so it is a cycle, but the cost is too high.

So a more efficient BFS approach is used: **Kahn's algorithm**, based on indegree.

## Topological sort and Kahn's algorithm

**Topological sort:** a linear ordering of vertices such that for every edge U→V, U appears before V. Think of it as priority: U has higher priority than V, so U comes first.

**Indegree and topo sort:** an incoming edge U→V means U must come before V. A node with indegree 0 has nothing that must come before it, so it has the highest priority. That is the intuition of Kahn's algorithm.

Whiteboard: Kahn's algorithm steps and indegree intuition

Kahn's algorithm: steps, and why indegree 0 does not mean "no cycle".

1. Pick all nodes with indegree 0 and put them in the queue (they have top priority). Remove them from the graph.
2. Take nodes from the queue one by one and reduce the indegree of their neighbours.
3. If a neighbour's indegree becomes 0, add it to the queue. Repeat.
4. The order in which nodes come out of the queue is your linear ordering.
5. If the number of nodes that came out is **not equal** to the total number of nodes, there is a cycle (some nodes never reached indegree 0).

**Q: If a directed graph has a node with indegree 0, does that mean it has no cycle?** **No.** A graph can have some nodes with indegree 0 and still contain a cycle elsewhere (e.g. a node pointing into a separate cycle).

**Theorem:** if every node of a directed graph has a positive indegree, the graph contains a cycle. The reverse is **not** true, as the box above shows.

**DFS topo sort:** run DFS, push each node onto a stack after its dfs call completes, then empty the stack to get the order.

## Shortest path algorithms

- **Undirected, unit weights:** BFS. Same algorithm as shortest path in a matrix.
- **DAG (directed acyclic graph):** topo sort with DFS, then relax edges in that order. It only works for a DAG because topo order exists only without cycles.
- **Dijkstra (non-negative weights):** always finalise the vertex with the shortest known distance, then update the distances of its neighbours through it.

After Dijkstra finishes, the parent links form a **shortest-path tree**: a spanning tree where the path from the source to every node is the shortest one. This is not the same as a minimum spanning tree.

[Proof of correctness for Dijkstra (video)](https://www.youtube.com/watch?v=OA-NloUxxxQ)

### Still to add

Bellman-Ford, Prim's, Union-Find, and DFS vs BFS complexity on multi-edge graphs.

Graphs revision notes. Whiteboard photos are my own.
